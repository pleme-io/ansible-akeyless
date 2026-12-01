#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: gateway_producer_mssql
short_description: Manages a Microsoft SQL Server gateway producer (deprecated; prefer akeyless_dynamic_secret_mssql)
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage gateway_producer_mssql resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    delete_protection:
      description: "Protection from accidental deletion of this item"
      type: str
    mssql_create_statements:
      description: "MSSQL Creation statements"
      type: str
    mssql_dbname:
      description: "MSSQL Name"
      type: str
    mssql_host:
      description: "MSSQL Host"
      type: str
    mssql_password:
      description: "MSSQL Password"
      type: str
    mssql_port:
      description: "MSSQL Port"
      type: str
    mssql_revocation_statements:
      description: "MSSQL Revocation statements"
      type: str
    mssql_username:
      description: "MSSQL Username"
      type: str
    name:
      description: "Producer name"
      type: str
      required: true
    producer_encryption_key_name:
      description: "Dynamic producer encryption key"
      type: str
    tags:
      description: "List of the tags attached to this secret"
      type: list
      elements: str
    target_name:
      description: "Target name"
      type: str
    user_ttl:
      description: "User TTL"
      type: str
'''

EXAMPLES = r'''
- name: Create gateway_producer_mssql
  gateway_producer_mssql:
    state: present

- name: Delete gateway_producer_mssql
  gateway_producer_mssql:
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
    'delete_protection': {'type': 'str'},
    'mssql_create_statements': {'type': 'str'},
    'mssql_dbname': {'type': 'str'},
    'mssql_host': {'type': 'str'},
    'mssql_password': {'type': 'str'},
    'mssql_port': {'type': 'str'},
    'mssql_revocation_statements': {'type': 'str'},
    'mssql_username': {'type': 'str'},
    'name': {'type': 'str', 'required': True},
    'producer_encryption_key_name': {'type': 'str'},
    'tags': {'type': 'list', 'elements': 'str'},
    'target_name': {'type': 'str'},
    'user_ttl': {'type': 'str'},
    'gateway_url': {'type': 'str'},
    'access_id': {'type': 'str'},
    'access_key': {'type': 'str', 'no_log': True},
    'access_type': {'type': 'str', 'default': 'access_key'},
}


def main():
    run_standard_crud(
        argument_spec=argument_spec,
        resource_label="gateway_producer_mssql",
        sdk_create=("GatewayCreateProducerMSSQL", "gateway_create_producer_mssql"),
        sdk_update=("GatewayUpdateProducerMSSQL", "gateway_update_producer_mssql"),
        sdk_delete=("GatewayDeleteProducer", "gateway_delete_producer"),
        sdk_read=("GatewayGetProducer", "gateway_get_producer"),
    )


if __name__ == '__main__':
    main()
