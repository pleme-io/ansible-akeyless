#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: gateway_producer_gcp
short_description: Manages a GCP gateway producer (deprecated; prefer akeyless_dynamic_secret_gcp)
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage gateway_producer_gcp resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    delete_protection:
      description: "Protection from accidental deletion of this item"
      type: str
    gcp_cred_type:
      description: ""
      type: str
    gcp_key:
      description: "Base64-encoded service account private key text"
      type: str
    gcp_key_algo:
      description: "Service account key algorithm, e.g. KEY_ALG_RSA_1024"
      type: str
    gcp_sa_email:
      description: "The email of the fixed service acocunt to generate keys or tokens for. (revelant for service-account-type=fixed)"
      type: str
    gcp_token_scopes:
      description: "Access token scopes list, e.g. scope1,scope2"
      type: str
    name:
      description: "Producer name"
      type: str
      required: true
    producer_encryption_key_name:
      description: "Dynamic producer encryption key"
      type: str
    role_binding:
      description: "Role binding definitions in json format"
      type: str
    service_account_type:
      description: "The type of the gcp dynamic secret. Options[fixed, dynamic]"
      type: str
      required: true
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
- name: Create gateway_producer_gcp
  gateway_producer_gcp:
    state: present

- name: Delete gateway_producer_gcp
  gateway_producer_gcp:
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
    'gcp_cred_type': {'type': 'str'},
    'gcp_key': {'type': 'str'},
    'gcp_key_algo': {'type': 'str'},
    'gcp_sa_email': {'type': 'str'},
    'gcp_token_scopes': {'type': 'str'},
    'name': {'type': 'str', 'required': True},
    'producer_encryption_key_name': {'type': 'str'},
    'role_binding': {'type': 'str'},
    'service_account_type': {'type': 'str', 'required': True},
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
        resource_label="gateway_producer_gcp",
        sdk_create=("GatewayCreateProducerGcp", "gateway_create_producer_gcp"),
        sdk_update=("GatewayUpdateProducerGcp", "gateway_update_producer_gcp"),
        sdk_delete=("GatewayDeleteProducer", "gateway_delete_producer"),
        sdk_read=("GatewayGetProducer", "gateway_get_producer"),
    )


if __name__ == '__main__':
    main()
