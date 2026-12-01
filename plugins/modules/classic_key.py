#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: classic_key
short_description: Manages a classic cryptographic key
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage classic_key resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    alg:
      description: "Classic key algorithm: AES128GCM, AES256GCM, AES128SIV, AES256SIV, RSA1024, RSA2048, RSA3072, RSA4096, EC256, EC384"
      type: str
      required: true
    cert_file_data:
      description: "Certificate PEM data (for RSA keys)"
      type: str
    delete_protection:
      description: "Enable delete protection"
      type: bool
    description:
      description: "Key description"
      type: str
    gpg_alg:
      description: "gpg alg: Relevant only if GPG key type selected; options: [RSA1024, RSA2048, RSA3072, RSA4096, Ed25519]"
      type: str
    key_data:
      description: "Key material (base64 encoded)"
      type: str
    name:
      description: "ClassicKey name"
      type: str
      required: true
    protection_key_name:
      description: "Encryption key used to protect this key"
      type: str
    tags:
      description: "Tags for the key"
      type: list
      elements: str
'''

EXAMPLES = r'''
- name: Create classic_key
  classic_key:
    state: present

- name: Delete classic_key
  classic_key:
    state: absent
'''

RETURN = r'''
# No computed fields
'''

from ansible_collections.drzln0.akeyless.plugins.module_utils.akeyless_client import (
    run_standard_crud,
)

argument_spec = {
    'state': {'type': 'str', 'choices': ['present', 'absent'], 'default': 'present'},
    'alg': {'type': 'str', 'required': True},
    'cert_file_data': {'type': 'str', 'no_log': True},
    'delete_protection': {'type': 'bool'},
    'description': {'type': 'str'},
    'gpg_alg': {'type': 'str'},
    'key_data': {'type': 'str', 'no_log': True},
    'name': {'type': 'str', 'required': True},
    'protection_key_name': {'type': 'str'},
    'tags': {'type': 'list', 'elements': 'str'},
    'gateway_url': {'type': 'str'},
    'access_id': {'type': 'str'},
    'access_key': {'type': 'str', 'no_log': True},
    'access_type': {'type': 'str', 'default': 'access_key'},
}


def main():
    run_standard_crud(
        argument_spec=argument_spec,
        resource_label="classic_key",
        sdk_create=("CreateClassicKey", "create_classic_key"),
        sdk_update=("UpdateItem", "update_item"),
        sdk_delete=("DeleteItem", "delete_item"),
        sdk_read=("DescribeItem", "describe_item"),
    )


if __name__ == '__main__':
    main()
