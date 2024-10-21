# Hive

Let's define some variables which will be used during this instruction:
- REMOTE_USER_NAME:
    - Description: name of the user on all nodes (must be given by instructor)
    - Default: 'team'
- REMOTE_USER_PASS
    - Description: password of user above (must be given by instructor)
- HADOOP_USER_PASS
    - Description: password for the hadoop user for all nodes (simply generate hard password for hadoop user yourself)
- All variables from config.yaml (i.e. external, jump_node.name, etc.)

Remarks:
- One's SSH public key must be previously put into the JumpNode by the instructor
- If 'sudo' is used, then value of REMOTE_USER_PASS must be passed, if required
- If after some commands execution one will be asked to press 'Enter' or pass "yes", please, do so
- When notation \$(variable_name) is used, it means that you should pass the value of this variable, i.e:
```bash
REMOTE_USER_NAME    = team
external            = 91.142.74.206

ssh $(REMOTE_USER_NAME)@$(external)
# The commmand above must be replaced with values of variables
ssh team@91.142.74.206
```

Let's start!
