#!/usr/bin/python
# -*- coding: utf-8 -*-

# (c) 2018, Hans-Christian Halfbrodt <ansible-hc at halfbrodt.org>
# (c) 2025, Ronny Forberger <ronnyforberger@ronnyforberger.de>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
# see also https://github.com/hc42/ansible-ezjail

from __future__ import absolute_import, division, print_function
__metaclass__ = type

ANSIBLE_METADATA = {
    'metadata_version': '1.1',
    'status': ['preview'],
    'supported_by': 'community'
}


DOCUMENTATION = '''
---
module: ezjail_run_command
version_added: "1.0"
author:
  - Ronny Forberger (@ronnyforberger)
short_description: Run commands on an EZJail
description:
  - The purpose of this module is to run commands on an ezjail with ezjail-admin.
notes:
  - Developed for FreeBSD
options:
  name:
    description: The jail name (used as identifier)
    required: true
  command:
    description:
      - Command to run
    required: true
    default: null
'''

EXAMPLES = '''
- name: Run command
  ezjail_run_command:
    name: www
    command: "echo test"
'''

RETURN = '''
changed:
    description: if the jail has been modified or state has changed
    type: bool
    returned: success
msg:
    description: The performed action or error message
    type: str
    returned: always
'''

from ansible.module_utils.basic import AnsibleModule
import re
import fileinput

MODULE_SPECS = dict(
    argument_spec=dict(
        name=dict(required=True, type='str'),
        command=dict(required=True, type='str'),
    ),
    supports_check_mode=True
)

class FailedException(Exception):
    ''' raised if any action fails '''

    def __init__(self, msg):
        self.msg = msg


def ezjail_admin(module, *params, **cmd_options):
    ''' execute ezjail-admin command '''

    cmd = module.get_bin_path('ezjail-admin', required=True)
    if 'check_rc' not in cmd_options:
        cmd_options['check_rc'] = True
    #return module.run_command(' '.join([cmd] + list(params)), **cmd_options)
    return module.run_command([cmd] + list(params), **cmd_options)


def run_command(module):
    name = module.params['name']
    command = module.params['command']
    ezjail_admin(module, "console", "-e", command, name)
    return dict(changed=True, msg='Jail %s command run' % (name))


def main():
    ''' execute module '''

    module = AnsibleModule(**MODULE_SPECS)
    try:
        result = run_command(module)
        module.exit_json(**result)
    except FailedException as e:
        module.fail_json(msg=e.msg)

if __name__ == '__main__':
    main()
