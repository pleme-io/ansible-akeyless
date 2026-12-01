#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: gateway_producer_ldap
short_description: Manages an LDAP gateway producer (deprecated; prefer akeyless_dynamic_secret_ldap)
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage gateway_producer_ldap resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    bind_dn:
      description: "Bind DN"
      type: str
    bind_dn_password:
      description: "Bind DN Password"
      type: str
    delete_protection:
      description: "Protection from accidental deletion of this item"
      type: str
    external_username:
      description: "Fixed user"
      type: str
    ldap_ca_cert:
      description: "CA Certificate File Content"
      type: str
    ldap_url:
      description: "LDAP Server URL"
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
    token_expiration:
      description: "Token expiration"
      type: str
    user_attribute:
      description: "User Attribute"
      type: str
    user_dn:
      description: "User DN"
      type: str
    user_ttl:
      description: "User TTL"
      type: str
'''

EXAMPLES = r'''
- name: Create gateway_producer_ldap
  gateway_producer_ldap:
    state: present

- name: Delete gateway_producer_ldap
  gateway_producer_ldap:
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
    'bind_dn': {'type': 'str'},
    'bind_dn_password': {'type': 'str'},
    'delete_protection': {'type': 'str'},
    'external_username': {'type': 'str'},
    'ldap_ca_cert': {'type': 'str'},
    'ldap_url': {'type': 'str'},
    'name': {'type': 'str', 'required': True},
    'producer_encryption_key_name': {'type': 'str'},
    'tags': {'type': 'list', 'elements': 'str'},
    'target_name': {'type': 'str'},
    'token_expiration': {'type': 'str'},
    'user_attribute': {'type': 'str'},
    'user_dn': {'type': 'str'},
    'user_ttl': {'type': 'str'},
    'gateway_url': {'type': 'str'},
    'access_id': {'type': 'str'},
    'access_key': {'type': 'str', 'no_log': True},
    'access_type': {'type': 'str', 'default': 'access_key'},
}


def main():
    run_standard_crud(
        argument_spec=argument_spec,
        resource_label="gateway_producer_ldap",
        sdk_create=("GatewayCreateProducerLdap", "gateway_create_producer_ldap"),
        sdk_update=("GatewayUpdateProducerLdap", "gateway_update_producer_ldap"),
        sdk_delete=("GatewayDeleteProducer", "gateway_delete_producer"),
        sdk_read=("GatewayGetProducer", "gateway_get_producer"),
    )


if __name__ == '__main__':
    main()
