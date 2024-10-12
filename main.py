import argparse

import paramiko
import yaml


def prepare():
    ssh = paramiko.SSHClient()

    # Kinda unsafe, but why not
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    with open("config.yaml", "r") as file:
        try:
            config = yaml.safe_load(file)
        except yaml.YAMLError as exc:
            print(exc)

    ssh.connect(
        hostname=config.hosts.external,
        username=config.username,
        key_filename=config.ssh_key_file,
    )

    return ssh, config


def setup_hw1(ssh, config):
    ssh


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
