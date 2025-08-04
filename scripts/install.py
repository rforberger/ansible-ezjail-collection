#!/usr/bin/env python3

import subprocess
import tomllib
import sys

config_file_path = "./ansible-ezjail-collection.toml"

def error(e, exit_code, func_name = None):
    if func_name:
        _func_name = func_name.__name__
    else:
        _func_name = __name__
    print(f"Error {_func_name}: {e}")
    sys.exit(exit_code)

def read_config():
  try:
      with open(config_file_path, "rb") as f:
        config = tomllib.load(f)
      return config
  except Exception as e:
      error(e, 3, read_config)


try:
    config = read_config()
    install_dir = f"{config["install"]["target_repo"]}/{config["install"]["collection_target_dir"]}"
except Exception as e:
    error(e, 1)

try:
    collections = config["collections"]["collections"]
except Exception as e:
    error(e, 4)

if config["install"]["install"] == "True":
    try:
        for collection in collections:
            install_cmd = ["ansible-galaxy", "collection", "install", "--force", collection, "-p", install_dir]
            process = subprocess.Popen(
                install_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True,
                bufsize=1
            )
            for line in iter(process.stdout.readline, ''):
                sys.stdout.write(line)
                sys.stdout.flush()  # Forces immediate printing

            if process.returncode == 0:
                print("OK")
    except Exception as e:
        error(e, 2)