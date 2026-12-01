#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: dfc_key
short_description: Manages a DFC (Data File Cryptography) key
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage dfc_key resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    alg:
      description: "DFC key algorithm: AES128GCM, AES256GCM, AES128SIV, AES256SIV, RSA1024, RSA2048, RSA3072, RSA4096"
      type: str
      required: true
    customer_frg_id:
      description: "The customer fragment ID that will be used to create the DFC key (if empty, the key will be created independently of a customer fragment)"
      type: str
    delete_protection:
      description: "Enable delete protection"
      type: bool
    description:
      description: "Key description"
      type: str
    name:
      description: "DFCKey name"
      type: str
      required: true
    split_level:
      description: "Number of key fragments (2-5)"
      type: int
    tag:
      description: "List of the tags attached to this DFC key"
      type: list
      elements: str
'''

EXAMPLES = r'''
- name: Create dfc_key
  dfc_key:
    state: present

- name: Delete dfc_key
  dfc_key:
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
    'customer_frg_id': {'type': 'str'},
    'delete_protection': {'type': 'bool'},
    'description': {'type': 'str'},
    'name': {'type': 'str', 'required': True},
    'split_level': {'type': 'int'},
    'tag': {'type': 'list', 'elements': 'str'},
    'gateway_url': {'type': 'str'},
    'access_id': {'type': 'str'},
    'access_key': {'type': 'str', 'no_log': True},
    'access_type': {'type': 'str', 'default': 'access_key'},
}


def main():
    run_standard_crud(
        argument_spec=argument_spec,
        resource_label="dfc_key",
        sdk_create=("CreateDFCKey", "create_dfc_key"),
        sdk_update=("UpdateItem", "update_item"),
        sdk_delete=("DeleteItem", "delete_item"),
        sdk_read=("DescribeItem", "describe_item"),
    )


if __name__ == '__main__':
    main()
