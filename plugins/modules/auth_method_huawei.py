#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: auth_method_huawei
short_description: Manages a Huawei authentication method in Akeyless Vault
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage auth_method_huawei resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    access_expires:
      description: "Access expiration date in Unix timestamp (select 0 for access without
expiry date)"
      type: int
    auth_url:
      description: "sts URL"
      type: str
    bound_domain_id:
      description: "A list of domain IDs that the access is restricted to"
      type: list
      elements: str
    bound_domain_name:
      description: "A list of domain names that the access is restricted to"
      type: list
      elements: str
    bound_ips:
      description: "A CIDR whitelist with the IPs that the access is restricted to"
      type: list
      elements: str
    bound_tenant_id:
      description: "A list of full tenant ids that the access is restricted to"
      type: list
      elements: str
    bound_tenant_name:
      description: "A list of full tenant names that the access is restricted to"
      type: list
      elements: str
    bound_user_id:
      description: "A list of full user ids that the access is restricted to"
      type: list
      elements: str
    bound_user_name:
      description: "A list of full user-name that the access is restricted to"
      type: list
      elements: str
    force_sub_claims:
      description: "if true: enforce role-association must include sub claims"
      type: bool
    gw_bound_ips:
      description: "A CIDR whitelist with the GW IPs that the access is restricted to"
      type: list
      elements: str
    jwt_ttl:
      description: "Jwt TTL"
      type: int
    name:
      description: "Auth Method name"
      type: str
      required: true
'''

EXAMPLES = r'''
- name: Create auth_method_huawei
  auth_method_huawei:
    state: present

- name: Delete auth_method_huawei
  auth_method_huawei:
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
    'access_expires': {'type': 'int'},
    'auth_url': {'type': 'str'},
    'bound_domain_id': {'type': 'list', 'elements': 'str'},
    'bound_domain_name': {'type': 'list', 'elements': 'str'},
    'bound_ips': {'type': 'list', 'elements': 'str'},
    'bound_tenant_id': {'type': 'list', 'elements': 'str'},
    'bound_tenant_name': {'type': 'list', 'elements': 'str'},
    'bound_user_id': {'type': 'list', 'elements': 'str'},
    'bound_user_name': {'type': 'list', 'elements': 'str'},
    'force_sub_claims': {'type': 'bool'},
    'gw_bound_ips': {'type': 'list', 'elements': 'str'},
    'jwt_ttl': {'type': 'int'},
    'name': {'type': 'str', 'required': True},
    'gateway_url': {'type': 'str'},
    'access_id': {'type': 'str'},
    'access_key': {'type': 'str', 'no_log': True},
    'access_type': {'type': 'str', 'default': 'access_key'},
}


def main():
    run_standard_crud(
        argument_spec=argument_spec,
        resource_label="auth_method_huawei",
        sdk_create=("CreateAuthMethodHuawei", "create_auth_method_huawei"),
        sdk_update=("UpdateAuthMethod", "update_auth_method"),
        sdk_delete=("DeleteAuthMethod", "delete_auth_method"),
        sdk_read=("GetAuthMethod", "get_auth_method"),
    )


if __name__ == '__main__':
    main()
