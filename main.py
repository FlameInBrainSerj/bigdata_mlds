import argparse
import os
from time import sleep

import yaml
from dotenv import load_dotenv
from scp import SCPClient

from ssh import ssh


def prepare():
    load_dotenv()
    with open("config.yaml", "r") as file:
        try:
            config = yaml.safe_load(file)
        except yaml.YAMLError as exc:
            print(exc)
    return config


def make_hosts_file(config):
    return "\n".join(
        [
            config[node]["ip"] + "    " + config[node]["name"]
            for node in ["jump_node", "name_node", "data_node_00", "data_node_01"]
        ]
    )


def make_user_key(client, config):
    client.send_shell(
        "sudo adduser hadoop",
        stdin=[
            os.getenv("REMOTE_USER_PASS"),
            os.getenv("HADOOP_USER_PASS"),
            os.getenv("HADOOP_USER_PASS"),
            "",
            "",
            "",
            "",
            "",
            "",
            "y",
        ],
    )
    hosts = make_hosts_file(config)
    client.send_shell(f"sudo echo '{hosts}' > /etc/hosts")
    client.send_shell("sudo -i -u hadoop")
    client.send_shell("ssh-keygen\n\n")
    client.send_shell("cat ~/.ssh/id.pub >> ~/.ssh/authorized_keys")


def hw1(config):
    # Yup, looks like some pornography
    # Feels like one too
    client = ssh(
        config["external"], os.getenv("REMOTE_USER_NAME"), config["ssh_key_file"]
    )
    client.open_shell()
    make_user_key(client, config)
    client.send_shell(f"wget {config["hadoop"]["url"]}")
    # Костыли ееее
    input("PLEASE PRESS ENTER WHEN HADOOP IS DOWNLOADED")
    return
    for node in ["name_node", "data_node_00", "data_node_01"]:
        client.send_shell(f"ssh {os.getenv('REMOTE_USER_NAME')}@{config[node]['name']}")
        client.send_shell("yes")
        client.send_shell(os.getenv("REMOTE_USER_PASS"))
        make_user_key(client, config)
        client.send_shell(
            f"ssh-copy-id hadoop@{config['jump_node']['name']}",
            stdin=f"yes\n{os.getenv('HADOOP_USER_PASS')}",
        )
        client.send_shell("exit")

    for node in ["name_node", "data_node_00", "data_node_01"]:
        client.send_shell(
            f"scp ~/.ssh/authorized_keys hadoop@{config[node]['name']}:/home/hadoop/.ssh/"
        )
        client.send_shell(os.getenv("HADOOP_USER_PASS"))
        sleep(0.5)
        client.send_shell(
            f"scp hadoop-3.4.0.tar.gz {config[node]['name']}:/home/hadoop/"
        )
        input("PLEASE PRESS ENTER WHEN HADOOP IS DOWNLOADED")
        client.send_shell(f"ssh {config[node]['name']}")
        client.send_shell("tar -xvzf hadoop-3.4.0.tar.gz")
        input("PLEASE PRESS ENTER WHEN HADOOP IS UNPACKED")
        client.send_shell("exit")

    client.send_shell("mkdir temp")
    client.send_shell("mkdir profile")
    client.send_shell("rm hadoop-3.4.0.tar.gz")

    scp = SCPClient(client.client.get_transport())
    scp.put("./hadoop_config/generated/hadoop-env.sh", "/home/hadoop/temp")
    scp.put("./hadoop_config/generated/core-site.xml", "/home/hadoop/temp")
    scp.put("./hadoop_config/generated/workers", "/home/hadoop/temp")
    scp.put("./hadoop_config/generated/hdfs-site.xml", "/home/hadoop/temp")
    scp.put("./hadoop_config/generated/.profile", "/home/hadoop/profile")
    scp.put("./nginx/generated/nn", "/etc/nginx/sites-available/")
    scp.close()

    for node in ["name_node", "data_node_00", "data_node_01"]:
        client.send_shell(
            f"scp -r ~/temp/ {config[node]['name']}:/home/hadoop/hadoop-3.4.0/etc/hadoop/"
        )
        sleep(2)
        client.send_shell(
            f"scp  ~/profile/.profile {config[node]['name']}:/home/hadoop/"
        )
        sleep(0.5)
        client.send_shell(f"ssh {config[node]['name']}")
        client.send_shell("source ~/.profile")
        client.send_shell("exit")

    client.send_shell("rm -rf temp; rm -rf profile")

    client.send_shell(f"ssh {config['name_node']['name']}")
    client.send_shell("cd hadoop-3.4.0")
    client.send_shell("bin/hdfs namenode -format")
    sleep(5)
    client.send_shell("sbin/start-dfs.sh")
    sleep(5)
    client.send_shell("exit")

    client.send_shell(
        "sudo ln -s /etc/nginx/sites-available/nn /etc/nginx/sites-enabled/nn"
    )
    client.send_shell("sudo systemctl reload nginx")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="Automated solution for Hadoop setup",
        description="Using this script you can automatically solve homeworks on BigData course @ HSE MLDS",
    )
    parser.add_argument(
        "task",
        type=int,
        help="Which HW to solve, for homeworks >1 we assume that HW below the specified number were done.",
    )
    parser.add_argument(
        "action", type=str, help="Allows you to shutdown everything using 'off'"
    )
    config = prepare()
    hw1(config)
