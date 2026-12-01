#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: gateway_producer_k8s
short_description: Manages a native Kubernetes gateway producer (deprecated; prefer akeyless_dynamic_secret_k8s)
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage gateway_producer_k8s resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    delete_protection:
      description: "Protection from accidental deletion of this item"
      type: str
    k8s_cluster_ca_cert:
      description: "K8S cluster CA certificate"
      type: str
    k8s_cluster_endpoint:
      description: "K8S cluster URL endpoint"
      type: str
    k8s_cluster_token:
      description: "K8S cluster Bearer token"
      type: str
    k8s_namespace:
      description: "K8S namespace"
      type: str
    k8s_service_account:
      description: "K8S service account"
      type: str
    name:
      description: "Producer name"
      type: str
      required: true
    producer_encryption_key_name:
      description: "Dynamic producer encryption key"
      type: str
    secure_access_allow_port_forwading:
      description: ""
      type: bool
    secure_access_cluster_endpoint:
      description: ""
      type: str
    secure_access_dashboard_url:
      description: ""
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
- name: Create gateway_producer_k8s
  gateway_producer_k8s:
    state: present

- name: Delete gateway_producer_k8s
  gateway_producer_k8s:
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
    'k8s_cluster_ca_cert': {'type': 'str'},
    'k8s_cluster_endpoint': {'type': 'str'},
    'k8s_cluster_token': {'type': 'str'},
    'k8s_namespace': {'type': 'str'},
    'k8s_service_account': {'type': 'str'},
    'name': {'type': 'str', 'required': True},
    'producer_encryption_key_name': {'type': 'str'},
    'secure_access_allow_port_forwading': {'type': 'bool'},
    'secure_access_cluster_endpoint': {'type': 'str'},
    'secure_access_dashboard_url': {'type': 'str'},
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
        resource_label="gateway_producer_k8s",
        sdk_create=("GatewayCreateProducerNativeK8S", "gateway_create_producer_native_k8_s"),
        sdk_update=("GatewayUpdateProducerNativeK8S", "gateway_update_producer_native_k8_s"),
        sdk_delete=("GatewayDeleteProducer", "gateway_delete_producer"),
        sdk_read=("GatewayGetProducer", "gateway_get_producer"),
    )


if __name__ == '__main__':
    main()
