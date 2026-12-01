#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: gateway_producer_rdp
short_description: Manages an RDP gateway producer (deprecated; prefer akeyless_dynamic_secret_rdp)
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage gateway_producer_rdp resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    allow_user_extend_session:
      description: "AllowUserExtendSession"
      type: int
    delete_protection:
      description: "Protection from accidental deletion of this item"
      type: str
    fixed_user_only:
      description: "Fixed user"
      type: str
    name:
      description: "Producer name"
      type: str
      required: true
    producer_encryption_key_name:
      description: "Dynamic producer encryption key"
      type: str
    rdp_admin_name:
      description: "RDP Admin Name"
      type: str
    rdp_admin_pwd:
      description: "RDP Admin password"
      type: str
    rdp_host_name:
      description: "Hostname"
      type: str
    rdp_host_port:
      description: "Port"
      type: str
    rdp_user_groups:
      description: "Groups"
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
    warn_user_before_expiration:
      description: "WarnBeforeUserExpiration"
      type: int
'''

EXAMPLES = r'''
- name: Create gateway_producer_rdp
  gateway_producer_rdp:
    state: present

- name: Delete gateway_producer_rdp
  gateway_producer_rdp:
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
    'allow_user_extend_session': {'type': 'int'},
    'delete_protection': {'type': 'str'},
    'fixed_user_only': {'type': 'str'},
    'name': {'type': 'str', 'required': True},
    'producer_encryption_key_name': {'type': 'str'},
    'rdp_admin_name': {'type': 'str'},
    'rdp_admin_pwd': {'type': 'str'},
    'rdp_host_name': {'type': 'str'},
    'rdp_host_port': {'type': 'str'},
    'rdp_user_groups': {'type': 'str'},
    'tags': {'type': 'list', 'elements': 'str'},
    'target_name': {'type': 'str'},
    'user_ttl': {'type': 'str'},
    'warn_user_before_expiration': {'type': 'int'},
    'gateway_url': {'type': 'str'},
    'access_id': {'type': 'str'},
    'access_key': {'type': 'str', 'no_log': True},
    'access_type': {'type': 'str', 'default': 'access_key'},
}


def main():
    run_standard_crud(
        argument_spec=argument_spec,
        resource_label="gateway_producer_rdp",
        sdk_create=("GatewayCreateProducerRdp", "gateway_create_producer_rdp"),
        sdk_update=("GatewayUpdateProducerRdp", "gateway_update_producer_rdp"),
        sdk_delete=("GatewayDeleteProducer", "gateway_delete_producer"),
        sdk_read=("GatewayGetProducer", "gateway_get_producer"),
    )


if __name__ == '__main__':
    main()
