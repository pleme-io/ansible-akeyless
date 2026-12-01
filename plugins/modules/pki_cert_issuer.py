#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2026, pleme-io
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: pki_cert_issuer
short_description: Manages a PKI certificate issuer
author:
  - "pleme-io (@pleme-io)"
extends_documentation_fragment:
  - drzln0.akeyless.auth
description:
  - Manage pki_cert_issuer resources.
options:
    state:
      description: Whether the resource should be present or absent.
      type: str
      choices: ["present", "absent"]
      default: present
    allow_any_name:
      description: "If set, clients can request certificates for any CN"
      type: bool
    allow_subdomains:
      description: "Allow certificates for subdomains of allowed domains"
      type: bool
    allowed_domains:
      description: "Comma-delimited list of allowed domains"
      type: str
    allowed_uri_sans:
      description: "Comma-delimited list of allowed URIs for URI SANs"
      type: str
    client_flag:
      description: "Flag certificates for client auth use"
      type: bool
    code_signing_flag:
      description: "Flag certificates for code signing use"
      type: bool
    country:
      description: "Comma-separated list of countries for issued certificate"
      type: str
    delete_protection:
      description: "Enable delete protection"
      type: bool
    description:
      description: "Description of the object"
      type: str
    key_usage:
      description: "Key usage: DigitalSignature, KeyAgreement, KeyEncipherment"
      type: str
    locality:
      description: "Locality for issued certificate"
      type: str
    name:
      description: "PKI certificate issuer name"
      type: str
      required: true
    not_enforce_hostnames:
      description: "Do not enforce hostnames"
      type: bool
    not_require_cn:
      description: "Do not require common name"
      type: bool
    organizational_units:
      description: "Organizational units for issued certificate"
      type: str
    organizations:
      description: "Organization for issued certificate"
      type: str
    postal_code:
      description: "Postal code for issued certificate"
      type: str
    province:
      description: "Province for issued certificate"
      type: str
    server_flag:
      description: "Flag certificates for server auth use"
      type: bool
    signer_key_name:
      description: "Key to sign certificates with"
      type: str
      required: true
    street_address:
      description: "Street address for issued certificate"
      type: str
    tag:
      description: "Tags for the PKI cert issuer"
      type: list
      elements: str
    ttl:
      description: "Certificate TTL"
      type: int
      required: true
'''

EXAMPLES = r'''
- name: Create pki_cert_issuer
  pki_cert_issuer:
    state: present

- name: Delete pki_cert_issuer
  pki_cert_issuer:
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
    'allow_any_name': {'type': 'bool'},
    'allow_subdomains': {'type': 'bool'},
    'allowed_domains': {'type': 'str'},
    'allowed_uri_sans': {'type': 'str'},
    'client_flag': {'type': 'bool'},
    'code_signing_flag': {'type': 'bool'},
    'country': {'type': 'str'},
    'delete_protection': {'type': 'bool'},
    'description': {'type': 'str'},
    'key_usage': {'type': 'str'},
    'locality': {'type': 'str'},
    'name': {'type': 'str', 'required': True},
    'not_enforce_hostnames': {'type': 'bool'},
    'not_require_cn': {'type': 'bool'},
    'organizational_units': {'type': 'str'},
    'organizations': {'type': 'str'},
    'postal_code': {'type': 'str'},
    'province': {'type': 'str'},
    'server_flag': {'type': 'bool'},
    'signer_key_name': {'type': 'str', 'required': True},
    'street_address': {'type': 'str'},
    'tag': {'type': 'list', 'elements': 'str'},
    'ttl': {'type': 'int', 'required': True},
    'gateway_url': {'type': 'str'},
    'access_id': {'type': 'str'},
    'access_key': {'type': 'str', 'no_log': True},
    'access_type': {'type': 'str', 'default': 'access_key'},
}


def main():
    run_standard_crud(
        argument_spec=argument_spec,
        resource_label="pki_cert_issuer",
        sdk_create=("CreatePKICertIssuer", "create_pki_cert_issuer"),
        sdk_update=("UpdatePKICertIssuer", "update_pki_cert_issuer"),
        sdk_delete=("DeleteItem", "delete_item"),
        sdk_read=("DescribeItem", "describe_item"),
    )


if __name__ == '__main__':
    main()
