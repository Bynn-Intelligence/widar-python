"""Generated from https://api.widar.com/openapi.json. Do not edit."""

from __future__ import annotations

from typing import Any, Mapping, Optional

from ._core import Resource

OPERATIONS = {
    "access_requests.create": ("POST", "/v1/access_requests", (), False),
    "access_requests.deny": ("POST", "/v1/access_requests/{access_request_id}/deny", ('access_request_id',), False),
    "access_requests.get": ("GET", "/v1/access_requests/{access_request_id}", ('access_request_id',), False),
    "access_requests.grant": ("POST", "/v1/access_requests/{access_request_id}/grant", ('access_request_id',), False),
    "access_requests.list": ("GET", "/v1/access_requests", (), False),
    "access_requests.request": ("POST", "/v1/public/trust_pages/{slug}/access_requests", ('slug',), True),
    "access_requests.revoke": ("POST", "/v1/access_requests/{access_request_id}/revoke", ('access_request_id',), False),
    "accreditations.apply": ("POST", "/v1/accreditations", (), False),
    "accreditations.get": ("GET", "/v1/accreditations/{accreditation_id}", ('accreditation_id',), False),
    "accreditations.list": ("GET", "/v1/accreditations", (), False),
    "accreditations.renew": ("POST", "/v1/accreditations/{accreditation_id}/renew", ('accreditation_id',), False),
    "accreditations.reply": ("POST", "/v1/accreditations/{accreditation_id}/messages", ('accreditation_id',), False),
    "accreditations.usage": ("GET", "/v1/accreditations/usage", (), False),
    "addons.list": ("GET", "/v1/billing/addons", (), False),
    "agent_payments.create": ("POST", "/v1/agent_payments", (), False),
    "agent_payments.get": ("GET", "/v1/agent_payments/{agent_payment_id}", ('agent_payment_id',), False),
    "agent_payments.list": ("GET", "/v1/agent_payments", (), False),
    "agent_prompts.get": ("GET", "/v1/agent_prompts/{name}", ('name',), False),
    "agent_prompts.list": ("GET", "/v1/agent_prompts", (), False),
    "alert_rules.create": ("POST", "/v1/alert_rules", (), False),
    "alert_rules.delete": ("DELETE", "/v1/alert_rules/{alert_rule_id}", ('alert_rule_id',), False),
    "alert_rules.list": ("GET", "/v1/alert_rules", (), False),
    "alert_rules.preview": ("GET", "/v1/alert_rules/{alert_rule_id}/preview", ('alert_rule_id',), False),
    "alert_rules.update": ("PATCH", "/v1/alert_rules/{alert_rule_id}", ('alert_rule_id',), False),
    "api_logs.get": ("GET", "/v1/request_logs/{request_id}", ('request_id',), False),
    "api_logs.list": ("GET", "/v1/request_logs", (), False),
    "assistant_actions.confirm": ("POST", "/v1/assistant/actions/{action_id}/confirm", ('action_id',), False),
    "assistant_actions.reject": ("POST", "/v1/assistant/actions/{action_id}/reject", ('action_id',), False),
    "attestation_measurements.create": ("POST", "/v1/systems/{system_id}/attestation_measurements", ('system_id',), False),
    "attestation_measurements.delete": ("DELETE", "/v1/systems/{system_id}/attestation_measurements/{measurement_id}", ('system_id', 'measurement_id'), False),
    "attestation_measurements.list": ("GET", "/v1/systems/{system_id}/attestation_measurements", ('system_id',), False),
    "attestations.create": ("POST", "/v1/certificates/attestations", (), False),
    "badge.get": ("GET", "/v1/badge", (), False),
    "badge.status": ("GET", "/v1/public/badges/{badge_id}", ('badge_id',), True),
    "badge.update": ("PATCH", "/v1/badge", (), False),
    "billing.get": ("GET", "/v1/billing", (), False),
    "billing_activity.list": ("GET", "/v1/billing/activity", (), False),
    "certificate_log.consistency_proof": ("GET", "/v1/public/certificate_log/proofs/consistency", (), True),
    "certificate_log.get": ("GET", "/v1/public/certificate_log/entries/{index}", ('index',), True),
    "certificate_log.head": ("GET", "/v1/public/certificate_log/head", (), True),
    "certificate_log.inclusion_proof": ("GET", "/v1/public/certificate_log/proofs/inclusion", (), True),
    "certificate_log.list": ("GET", "/v1/public/certificate_log/entries", (), True),
    "certificates.attestation_nonce": ("POST", "/v1/certificates/attestation_nonce", (), False),
    "certificates.create": ("POST", "/v1/certificates", (), False),
    "certificates.download": ("GET", "/v1/certificates/{certificate_id}/chain", ('certificate_id',), False),
    "certificates.get": ("GET", "/v1/certificates/{certificate_id}", ('certificate_id',), False),
    "certificates.list": ("GET", "/v1/certificates", (), False),
    "certificates.renew": ("POST", "/v1/certificates/{certificate_id}/renew", ('certificate_id',), False),
    "certificates.revoke": ("POST", "/v1/certificates/{certificate_id}/revoke", ('certificate_id',), False),
    "checkout_sessions.create": ("POST", "/v1/checkout_sessions", (), False),
    "classifications.create": ("POST", "/v1/classifications", (), False),
    "compliance.export": ("GET", "/v1/compliance/export", (), False),
    "compliance.get": ("GET", "/v1/compliance", (), False),
    "compliance_alerts.acknowledge": ("POST", "/v1/compliance/alerts/{compliance_alert_id}/acknowledge", ('compliance_alert_id',), False),
    "compliance_alerts.list": ("GET", "/v1/compliance/alerts", (), False),
    "compliance_checks.get": ("GET", "/v1/compliance/checks/{compliance_check_id}", ('compliance_check_id',), False),
    "compliance_checks.list": ("GET", "/v1/compliance/checks", (), False),
    "compliance_checks.run": ("POST", "/v1/compliance/checks/{compliance_check_id}/run", ('compliance_check_id',), False),
    "compliance_checks.update": ("PATCH", "/v1/compliance/checks/{compliance_check_id}", ('compliance_check_id',), False),
    "compliance_packs.list": ("GET", "/v1/compliance/packs", (), False),
    "compliance_packs.update": ("PATCH", "/v1/compliance/packs/{system_id}", ('system_id',), False),
    "compliance_tasks.close": ("POST", "/v1/compliance/tasks/{compliance_task_id}/close", ('compliance_task_id',), False),
    "compliance_tasks.list": ("GET", "/v1/compliance/tasks", (), False),
    "compliance_tasks.update": ("PATCH", "/v1/compliance/tasks/{compliance_task_id}", ('compliance_task_id',), False),
    "connections.disconnect": ("DELETE", "/v1/connections/{connection_id}", ('connection_id',), False),
    "connections.list": ("GET", "/v1/connections", (), False),
    "conversations.ask": ("POST", "/v1/assistant/messages", (), False),
    "conversations.delete": ("DELETE", "/v1/assistant/conversations/{conversation_id}", ('conversation_id',), False),
    "conversations.get": ("GET", "/v1/assistant/conversations/{conversation_id}", ('conversation_id',), False),
    "conversations.list": ("GET", "/v1/assistant/conversations", (), False),
    "conversations.save": ("PUT", "/v1/assistant/conversations/{conversation_id}", ('conversation_id',), False),
    "credit.buy": ("POST", "/v1/credit", (), True),
    "detection_membership.get": ("GET", "/v1/detection_membership", (), False),
    "detection_membership.join": ("POST", "/v1/detection_membership/join", (), False),
    "detection_membership.leave": ("POST", "/v1/detection_membership/leave", (), False),
    "detection_membership.update": ("PATCH", "/v1/detection_membership", (), False),
    "detection_settings.get": ("GET", "/v1/settings/detection", (), False),
    "disclosure_kits.assets": ("GET", "/v1/systems/{system_id}/disclosure_kit/assets", ('system_id',), False),
    "disclosure_kits.get": ("GET", "/v1/systems/{system}/disclosure_kit", ('system',), False),
    "disclosure_kits.update": ("PATCH", "/v1/systems/{system}/disclosure_kit", ('system',), False),
    "disclosure_labels.list": ("GET", "/v1/public/disclosure/labels", (), True),
    "domains.create": ("POST", "/v1/domains", (), False),
    "domains.delete": ("DELETE", "/v1/domains/{domain_id}", ('domain_id',), False),
    "domains.get": ("GET", "/v1/domains/{domain_id}", ('domain_id',), False),
    "domains.list": ("GET", "/v1/domains", (), False),
    "domains.validate": ("POST", "/v1/domains/{domain_id}/validate", ('domain_id',), False),
    "downloads.list": ("GET", "/v1/downloads", (), False),
    "enrolment_tokens.create": ("POST", "/v1/systems/{system}/enrolment_tokens", ('system',), False),
    "enrolment_tokens.list": ("GET", "/v1/enrolment_tokens", (), False),
    "enrolment_tokens.revoke": ("POST", "/v1/enrolment_tokens/{enrolment_token_id}/revoke", ('enrolment_token_id',), False),
    "event_types.list": ("GET", "/v1/event_types", (), False),
    "events.get": ("GET", "/v1/events/{event_id}", ('event_id',), False),
    "events.list": ("GET", "/v1/events", (), False),
    "events.stream": ("GET", "/v1/realtime", (), False),
    "evidence_packs.compare": ("GET", "/v1/evidence_packs/{evidence_pack_id}/compare", ('evidence_pack_id',), False),
    "evidence_packs.compare_versions": ("GET", "/v1/systems/{system_id}/evidence_packs/compare", ('system_id',), False),
    "evidence_packs.download": ("GET", "/v1/evidence_packs/{evidence_pack_id}/download", ('evidence_pack_id',), False),
    "evidence_packs.generate": ("POST", "/v1/systems/{system}/evidence_packs/generate", ('system',), False),
    "evidence_packs.get": ("GET", "/v1/evidence_packs/{evidence_pack_id}", ('evidence_pack_id',), False),
    "evidence_packs.list": ("GET", "/v1/evidence_packs", (), False),
    "evidence_packs.list_versions": ("GET", "/v1/systems/{system}/evidence_packs", ('system',), False),
    "evidence_packs.share": ("POST", "/v1/evidence_packs/{evidence_pack_id}/share", ('evidence_pack_id',), False),
    "evidence_record.download": ("GET", "/v1/systems/{system}/evidence_record/download", ('system',), False),
    "evidence_record.get": ("GET", "/v1/systems/{system}/evidence_record", ('system',), False),
    "evidence_record.share": ("POST", "/v1/systems/{system}/evidence_record/share", ('system',), False),
    "evidence_shares.list": ("GET", "/v1/evidence_packs/{evidence_pack_id}/shares", ('evidence_pack_id',), False),
    "evidence_shares.open": ("GET", "/v1/public/shares/{token}", ('token',), True),
    "evidence_shares.revoke": ("POST", "/v1/evidence_packs/{evidence_pack_id}/shares/{share_id}/revoke", ('evidence_pack_id', 'share_id'), False),
    "evidence_shares.view": ("GET", "/v1/public/shares/{token}/view", ('token',), True),
    "external_schemes.list": ("GET", "/v1/external_schemes", (), False),
    "external_schemes.list_public": ("GET", "/v1/public/external_schemes", (), True),
    "held_items.list": ("GET", "/v1/billing/held_items", (), False),
    "hosted_manifests.get": ("GET", "/v1/public/manifests/{public_id}", ('public_id',), True),
    "install_manifests.create": ("POST", "/v1/installs/{install_id}/manifests", ('install_id',), True),
    "install_signatures.create": ("POST", "/v1/installs/{install_id}/signatures", ('install_id',), True),
    "installs.enrol": ("POST", "/v1/installs/enrol", (), True),
    "installs.get": ("GET", "/v1/installs/{install_id}", ('install_id',), False),
    "installs.keys": ("GET", "/v1/installs/{install_id}/keys", ('install_id',), True),
    "installs.list": ("GET", "/v1/installs", (), False),
    "installs.records": ("POST", "/v1/installs/{install_id}/records", ('install_id',), True),
    "installs.register": ("POST", "/v1/installs", (), True),
    "installs.report": ("POST", "/v1/installs/{install_id}/reports", ('install_id',), True),
    "interop_verifications.create": ("POST", "/v1/public/interop/verifications", (), True),
    "invites.list": ("GET", "/v1/invites", (), False),
    "key_check.get": ("GET", "/v1/key_check", (), False),
    "keys.create": ("POST", "/v1/keys", (), False),
    "keys.list": ("GET", "/v1/keys", (), False),
    "keys.revoke": ("DELETE", "/v1/keys/{key_id}", ('key_id',), False),
    "keys.roll": ("POST", "/v1/keys/{key_id}/roll", ('key_id',), False),
    "keys.update": ("PATCH", "/v1/keys/{key_id}", ('key_id',), False),
    "legal_entity.get": ("GET", "/v1/legal_entity", (), False),
    "legal_entity.submit": ("POST", "/v1/legal_entity/submit", (), False),
    "legal_entity.update": ("PATCH", "/v1/legal_entity", (), False),
    "legal_entity.withdraw": ("POST", "/v1/legal_entity/withdraw", (), False),
    "legal_entity_messages.reply": ("POST", "/v1/legal_entity/messages", (), False),
    "licensees.create": ("POST", "/v1/systems/{system_id}/licensees", ('system_id',), False),
    "licensees.list": ("GET", "/v1/systems/{system_id}/licensees", ('system_id',), False),
    "manifests.create": ("POST", "/v1/manifests", (), False),
    "manifests.download": ("GET", "/v1/manifests/{manifest_id}/c2pa", ('manifest_id',), False),
    "manifests.get": ("GET", "/v1/manifests/{manifest_id}", ('manifest_id',), False),
    "mark_records.get": ("GET", "/v1/mark_records/{mark_record_id}", ('mark_record_id',), False),
    "mark_records.list": ("GET", "/v1/mark_records", (), False),
    "marking.export": ("GET", "/v1/marking/export", (), False),
    "marking_batches.create": ("POST", "/v1/marking_batches", (), False),
    "marking_batches.download": ("GET", "/v1/marking_batches/{marking_batch_id}/download", ('marking_batch_id',), False),
    "marking_batches.get": ("GET", "/v1/marking_batches/{marking_batch_id}", ('marking_batch_id',), False),
    "marking_batches.list": ("GET", "/v1/marking_batches", (), False),
    "marking_failures.get": ("GET", "/v1/marking_failures/{failure_id}", ('failure_id',), False),
    "marking_failures.list": ("GET", "/v1/marking_failures", (), False),
    "marking_failures.resolve": ("POST", "/v1/marking_failures/{marking_failure_id}/resolve", ('marking_failure_id',), False),
    "marking_stats.get": ("GET", "/v1/marking/stats", (), False),
    "markings.create": ("POST", "/v1/markings", (), False),
    "mcp_server.get": ("GET", "/v1/mcp_server", (), False),
    "member_listing.get": ("GET", "/v1/member_listing", (), False),
    "member_listing.publish": ("POST", "/v1/member_listing/publish", (), False),
    "member_listing.submit": ("POST", "/v1/member_listing/submit", (), False),
    "member_listing.unpublish": ("POST", "/v1/member_listing/unpublish", (), False),
    "member_listing.update": ("PATCH", "/v1/member_listing", (), False),
    "member_listing.withdraw": ("POST", "/v1/member_listing/withdraw", (), False),
    "member_sign_ins.list": ("GET", "/v1/members/sign_ins", (), False),
    "members.get": ("GET", "/v1/public/members/{slug}", ('slug',), True),
    "members.list": ("GET", "/v1/public/members", (), True),
    "overview.get": ("GET", "/v1/overview", (), False),
    "partner_brand.get": ("GET", "/v1/partner/brand", (), False),
    "partner_brand.update": ("PATCH", "/v1/partner/brand", (), False),
    "partner_revenue_share.get": ("GET", "/v1/partner/revenue_share", (), False),
    "partner_revenue_share.statement": ("GET", "/v1/partner/revenue_share/{period}/statement", ('period',), False),
    "partner_workspaces.create": ("POST", "/v1/partner/workspaces", (), False),
    "partner_workspaces.get": ("GET", "/v1/partner/workspaces/{workspace_id}", ('workspace_id',), False),
    "partner_workspaces.list": ("GET", "/v1/partner/workspaces", (), False),
    "partner_workspaces.resume": ("POST", "/v1/partner/workspaces/{workspace_id}/resume", ('workspace_id',), False),
    "partner_workspaces.suspend": ("POST", "/v1/partner/workspaces/{workspace_id}/suspend", ('workspace_id',), False),
    "plan.change": ("POST", "/v1/billing/plan", (), False),
    "plan.preview": ("GET", "/v1/billing/plan/preview", (), False),
    "plans.list": ("GET", "/v1/plans", (), True),
    "plugin_keys.create": ("POST", "/v1/plugin_keys", (), False),
    "plugin_keys.list": ("GET", "/v1/plugin_keys", (), False),
    "plugin_keys.revoke": ("POST", "/v1/plugin_keys/{plugin_key_id}/revoke", ('plugin_key_id',), False),
    "plugin_keys.roll": ("POST", "/v1/plugin_keys/{plugin_key_id}/roll", ('plugin_key_id',), False),
    "policies.compare": ("GET", "/v1/systems/{system}/policies/compare", ('system',), False),
    "policies.create": ("POST", "/v1/systems/{system}/policies", ('system',), False),
    "policies.discard": ("DELETE", "/v1/policies/{policy_id}", ('policy_id',), False),
    "policies.get": ("GET", "/v1/policies/{policie_id}", ('policie_id',), False),
    "policies.list": ("GET", "/v1/systems/{system}/policies", ('system',), False),
    "policies.publish": ("POST", "/v1/policies/{policy_id}/publish", ('policy_id',), False),
    "policies.update": ("PATCH", "/v1/policies/{policy_id}", ('policy_id',), False),
    "public_verifications.create": ("POST", "/v1/public/verifications", (), True),
    "public_verifications.feedback": ("POST", "/v1/public/verifications/{verification_id}/feedback", ('verification_id',), True),
    "public_verifications.result": ("GET", "/v1/public/verifications/{verification_id}/result", ('verification_id',), True),
    "public_verify_pages.get": ("GET", "/v1/public/verify_pages/{slug}", ('slug',), True),
    "realtime.create_token": ("POST", "/v1/realtime/tokens", (), False),
    "receipts.download": ("GET", "/v1/receipts/{receipt_id}/file", ('receipt_id',), False),
    "receipts.get": ("GET", "/v1/receipts/{receipt_id}", ('receipt_id',), False),
    "receipts.list": ("GET", "/v1/receipts", (), False),
    "recover.algorithms": ("GET", "/c2pa/softbinding/services/supportedAlgorithms", (), True),
    "recover.by_binding": ("POST", "/c2pa/softbinding/matches/byBinding", (), False),
    "recover.by_binding_query": ("GET", "/c2pa/softbinding/matches/byBinding", (), False),
    "recover.by_content": ("POST", "/c2pa/softbinding/matches/byContent", (), True),
    "recover.manifest": ("GET", "/c2pa/softbinding/manifests/{manifestId}", ('manifestId',), True),
    "renewal_agents.list": ("GET", "/v1/renewal_agents", (), False),
    "route_reports.create": ("POST", "/v1/routes/{route_id}/reports", ('route_id',), False),
    "routes.capability_record": ("GET", "/v1/public/routes/{workspace}", ('workspace',), True),
    "routes.create": ("POST", "/v1/routes", (), False),
    "routes.delete": ("DELETE", "/v1/routes/{route_id}", ('route_id',), False),
    "routes.eligible": ("GET", "/v1/routes/eligible", (), False),
    "routes.export": ("GET", "/v1/routes/export", (), False),
    "routes.get": ("GET", "/v1/routes/{route_id}", ('route_id',), False),
    "routes.import": ("POST", "/v1/routes/import", (), False),
    "routes.list": ("GET", "/v1/routes", (), False),
    "routes.update": ("PATCH", "/v1/routes/{route_id}", ('route_id',), False),
    "routes.verify": ("POST", "/v1/routes/{route_id}/verify", ('route_id',), False),
    "sales_meetings.list": ("GET", "/v1/sales_meetings", (), False),
    "sales_meetings.slots": ("GET", "/v1/sales_meetings/slots", (), False),
    "search.query": ("GET", "/v1/search", (), False),
    "settings_certificates.get": ("GET", "/v1/settings/certificates", (), False),
    "settings_certificates.update": ("PATCH", "/v1/settings/certificates", (), False),
    "settings_classify.get": ("GET", "/v1/settings/classify", (), False),
    "settings_classify.update": ("PATCH", "/v1/settings/classify", (), False),
    "settings_data.get": ("GET", "/v1/settings/data", (), False),
    "settings_disclose.get": ("GET", "/v1/settings/disclose", (), False),
    "settings_disclose.update": ("PATCH", "/v1/settings/disclose", (), False),
    "settings_documents.get": ("GET", "/v1/settings/documents", (), False),
    "settings_documents.update": ("PATCH", "/v1/settings/documents", (), False),
    "settings_general.get": ("GET", "/v1/settings/general", (), False),
    "settings_marking.get": ("GET", "/v1/settings/marking", (), False),
    "settings_marking.update": ("PATCH", "/v1/settings/marking", (), False),
    "settings_notifications.get": ("GET", "/v1/settings/notifications", (), False),
    "settings_notifications.update": ("PATCH", "/v1/settings/notifications", (), False),
    "settings_security.get": ("GET", "/v1/settings/security", (), False),
    "settings_security.test": ("POST", "/v1/settings/security/test", (), False),
    "settings_security.update": ("PATCH", "/v1/settings/security", (), False),
    "settings_uses.get": ("GET", "/v1/settings/uses", (), False),
    "settings_uses.update": ("PATCH", "/v1/settings/uses", (), False),
    "settings_verify_pages.get": ("GET", "/v1/settings/verify_pages", (), False),
    "settings_verify_pages.update": ("PATCH", "/v1/settings/verify_pages", (), False),
    "setup.update": ("PATCH", "/v1/setup", (), False),
    "setup_steps.dismiss": ("POST", "/v1/overview/setup/{step}/dismiss", ('step',), False),
    "setup_steps.restore": ("POST", "/v1/overview/setup/{step}/restore", ('step',), False),
    "shared_results.get": ("GET", "/v1/public/shared_results/{slug}", ('slug',), True),
    "signatures.create": ("POST", "/v1/signatures", (), False),
    "signed_documents.get": ("GET", "/v1/signed_documents/{signed_document_id}", ('signed_document_id',), False),
    "signing_log.export": ("GET", "/v1/signing_log/export", (), False),
    "signing_log.list": ("GET", "/v1/signing_log", (), False),
    "signups.create": ("POST", "/v1/signups", (), True),
    "signups.verify": ("POST", "/v1/signups/{signup_id}/verify", ('signup_id',), True),
    "sso.discover": ("GET", "/v1/sso/discover", (), True),
    "sso.start": ("POST", "/v1/sso/start", (), True),
    "sso_sign_ins.list": ("GET", "/v1/settings/security/sign_ins", (), False),
    "support_tickets.create": ("POST", "/v1/support/tickets", (), False),
    "support_tickets.list": ("GET", "/v1/support/tickets", (), False),
    "systems.create": ("POST", "/v1/systems", (), False),
    "systems.get": ("GET", "/v1/systems/{system_id}", ('system_id',), False),
    "systems.list": ("GET", "/v1/systems", (), False),
    "systems.retire": ("POST", "/v1/systems/{system_id}/retire", ('system_id',), False),
    "systems.submit_validation": ("POST", "/v1/systems/{system_id}/submit_validation", ('system_id',), False),
    "systems.update": ("PATCH", "/v1/systems/{system_id}", ('system_id',), False),
    "test_runs.create": ("POST", "/v1/systems/{system}/test_runs", ('system',), False),
    "test_runs.get": ("GET", "/v1/test_runs/{test_run_id}", ('test_run_id',), False),
    "test_runs.list": ("GET", "/v1/systems/{system}/test_runs", ('system',), False),
    "test_triggers.create": ("POST", "/v1/test_triggers", (), False),
    "timestamp_authority.get": ("GET", "/v1/timestamp_authority", (), False),
    "timestamps.create": ("POST", "/v1/timestamps", (), False),
    "timestamps.get": ("GET", "/v1/timestamps/{timestamp_id}", ('timestamp_id',), False),
    "timestamps.list": ("GET", "/v1/timestamps", (), False),
    "timestamps.token": ("GET", "/v1/timestamps/{timestamp_id}/token", ('timestamp_id',), False),
    "timestamps.verify": ("POST", "/v1/timestamps/verify", (), False),
    "trust_page.get": ("GET", "/v1/trust_page", (), False),
    "trust_page.publish": ("POST", "/v1/trust_page/publish", (), False),
    "trust_page.unpublish": ("POST", "/v1/trust_page/unpublish", (), False),
    "trust_page.update": ("PATCH", "/v1/trust_page", (), False),
    "trust_pages.get": ("GET", "/v1/public/trust_pages/{slug}", ('slug',), True),
    "tsa_certificates.list": ("GET", "/v1/tsa_certificates", (), False),
    "tsa_credentials.create": ("POST", "/v1/tsa_credentials", (), False),
    "tsa_credentials.list": ("GET", "/v1/tsa_credentials", (), False),
    "tsa_credentials.revoke": ("POST", "/v1/tsa_credentials/{tsa_credential_id}/revoke", ('tsa_credential_id',), False),
    "upgrade_requests.list": ("GET", "/v1/upgrade_requests", (), False),
    "uploads.create": ("POST", "/v1/uploads", (), False),
    "uploads.get": ("GET", "/v1/uploads/{upload_id}", ('upload_id',), False),
    "usage.get": ("GET", "/v1/usage", (), False),
    "verifications.create": ("POST", "/v1/verifications", (), False),
    "verifications.export": ("GET", "/v1/verifications/export", (), False),
    "verifications.get": ("GET", "/v1/verifications/{verification_id}", ('verification_id',), False),
    "verifications.list": ("GET", "/v1/verifications", (), False),
    "verifications.result": ("GET", "/v1/verifications/{verification_id}/result", ('verification_id',), False),
    "verifications.share": ("POST", "/v1/verifications/{verification_id}/share", ('verification_id',), False),
    "verifications.unshare": ("DELETE", "/v1/verifications/{verification_id}/share", ('verification_id',), False),
    "verifications.update": ("PATCH", "/v1/verifications/{verification_id}", ('verification_id',), False),
    "verify_page_feedback.list": ("GET", "/v1/verify_pages/{verify_page_id}/feedback", ('verify_page_id',), False),
    "verify_page_feedback.review": ("POST", "/v1/verify_pages/{verify_page_id}/feedback/{feedback_id}/review", ('verify_page_id', 'feedback_id'), False),
    "verify_pages.check": ("POST", "/v1/public/verify_pages/{slug}/verifications", ('slug',), True),
    "verify_pages.create": ("POST", "/v1/verify_pages", (), False),
    "verify_pages.get": ("GET", "/v1/verify_pages/{verify_page_id}", ('verify_page_id',), False),
    "verify_pages.list": ("GET", "/v1/verify_pages", (), False),
    "verify_pages.publish": ("POST", "/v1/verify_pages/{verify_page_id}/publish", ('verify_page_id',), False),
    "verify_pages.unpublish": ("POST", "/v1/verify_pages/{verify_page_id}/unpublish", ('verify_page_id',), False),
    "verify_pages.update": ("PATCH", "/v1/verify_pages/{verify_page_id}", ('verify_page_id',), False),
    "watermark_keys.get": ("GET", "/v1/watermark_keys/{watermark_key_id}", ('watermark_key_id',), False),
    "watermark_keys.import": ("POST", "/v1/watermark_keys/import", (), False),
    "watermark_keys.import_registered": ("POST", "/v1/watermark_keys/{watermark_key_id}/import", ('watermark_key_id',), False),
    "watermark_keys.list": ("GET", "/v1/systems/{system}/watermark_keys", ('system',), False),
    "watermark_keys.list_imported": ("GET", "/v1/watermark_keys", (), False),
    "watermark_keys.register": ("POST", "/v1/watermark_keys/register", (), False),
    "watermark_keys.reply": ("POST", "/v1/watermark_keys/{watermark_key_id}/messages", ('watermark_key_id',), False),
    "watermark_keys.rotate": ("POST", "/v1/watermark_keys/{watermark_key_id}/rotate", ('watermark_key_id',), False),
    "watermark_keys.send_material": ("POST", "/v1/watermark_keys/{watermark_key_id}/material", ('watermark_key_id',), False),
    "watermark_keys.withdraw": ("POST", "/v1/watermark_keys/{watermark_key_id}/withdraw", ('watermark_key_id',), False),
    "webhook_deliveries.get": ("GET", "/v1/webhook_deliveries/{delivery_id}", ('delivery_id',), False),
    "webhook_deliveries.list": ("GET", "/v1/webhook_deliveries", (), False),
    "webhook_deliveries.resend": ("POST", "/v1/webhook_deliveries/{delivery_id}/resend", ('delivery_id',), False),
    "webhook_inbox.clear": ("DELETE", "/v1/webhook_inbox/requests", (), False),
    "webhook_inbox.get": ("GET", "/v1/webhook_inbox", (), False),
    "webhooks.create": ("POST", "/v1/webhook_endpoints", (), False),
    "webhooks.delete": ("DELETE", "/v1/webhook_endpoints/{endpoint_id}", ('endpoint_id',), False),
    "webhooks.get": ("GET", "/v1/webhook_endpoints/{endpoint_id}", ('endpoint_id',), False),
    "webhooks.health": ("GET", "/v1/webhook_endpoints/health", (), False),
    "webhooks.list": ("GET", "/v1/webhook_endpoints", (), False),
    "webhooks.public_key": ("GET", "/v1/webhooks/public_key", (), True),
    "webhooks.recover": ("POST", "/v1/webhook_endpoints/{endpoint_id}/recover", ('endpoint_id',), False),
    "webhooks.roll_secret": ("POST", "/v1/webhook_endpoints/{endpoint_id}/roll_secret", ('endpoint_id',), False),
    "webhooks.test": ("POST", "/v1/webhook_endpoints/{endpoint_id}/test", ('endpoint_id',), False),
    "webhooks.update": ("PATCH", "/v1/webhook_endpoints/{endpoint_id}", ('endpoint_id',), False),
    "workspace.get": ("GET", "/v1/workspace", (), False),
    "workspace_members.list": ("GET", "/v1/members", (), False),
}


class AccessRequests(Resource):
    """The `access_requests` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Ask for trust page documents: `POST /v1/access_requests`, `params` in the body."""
        return self._call("access_requests.create", (), params, idempotency_key, headers, timeout)

    def deny(self, access_request_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Deny an access request: `POST /v1/access_requests/{access_request_id}/deny`, `params` in the body."""
        return self._call("access_requests.deny", (access_request_id, ), params, idempotency_key, headers, timeout)

    def get(self, access_request_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get an access request: `GET /v1/access_requests/{access_request_id}`, `params` in the query."""
        return self._call("access_requests.get", (access_request_id, ), params, idempotency_key, headers, timeout)

    def grant(self, access_request_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Grant an access request: `POST /v1/access_requests/{access_request_id}/grant`, `params` in the body."""
        return self._call("access_requests.grant", (access_request_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List access requests: `GET /v1/access_requests`, `params` in the query."""
        return self._call("access_requests.list", (), params, idempotency_key, headers, timeout)

    def request(self, slug: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Request trust page documents: `POST /v1/public/trust_pages/{slug}/access_requests`, `params` in the body."""
        return self._call("access_requests.request", (slug, ), params, idempotency_key, headers, timeout)

    def revoke(self, access_request_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Revoke a grant: `POST /v1/access_requests/{access_request_id}/revoke`, `params` in the body."""
        return self._call("access_requests.revoke", (access_request_id, ), params, idempotency_key, headers, timeout)


class Accreditations(Resource):
    """The `accreditations` operations."""

    def apply(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Apply for accreditation: `POST /v1/accreditations`, `params` in the body."""
        return self._call("accreditations.apply", (), params, idempotency_key, headers, timeout)

    def get(self, accreditation_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get an accreditation: `GET /v1/accreditations/{accreditation_id}`, `params` in the query."""
        return self._call("accreditations.get", (accreditation_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List accreditations: `GET /v1/accreditations`, `params` in the query."""
        return self._call("accreditations.list", (), params, idempotency_key, headers, timeout)

    def renew(self, accreditation_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Renew an accreditation: `POST /v1/accreditations/{accreditation_id}/renew`, `params` in the body."""
        return self._call("accreditations.renew", (accreditation_id, ), params, idempotency_key, headers, timeout)

    def reply(self, accreditation_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Answer staff: `POST /v1/accreditations/{accreditation_id}/messages`, `params` in the body."""
        return self._call("accreditations.reply", (accreditation_id, ), params, idempotency_key, headers, timeout)

    def usage(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the fact-checker limits: `GET /v1/accreditations/usage`, `params` in the query."""
        return self._call("accreditations.usage", (), params, idempotency_key, headers, timeout)


class Addons(Resource):
    """The `addons` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the add-ons: `GET /v1/billing/addons`, `params` in the query."""
        return self._call("addons.list", (), params, idempotency_key, headers, timeout)


class AgentPayments(Resource):
    """The `agent_payments` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Pay with a shared payment token: `POST /v1/agent_payments`, `params` in the body."""
        return self._call("agent_payments.create", (), params, idempotency_key, headers, timeout)

    def get(self, agent_payment_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get an agent payment: `GET /v1/agent_payments/{agent_payment_id}`, `params` in the query."""
        return self._call("agent_payments.get", (agent_payment_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List agent payments: `GET /v1/agent_payments`, `params` in the query."""
        return self._call("agent_payments.list", (), params, idempotency_key, headers, timeout)


class AgentPrompts(Resource):
    """The `agent_prompts` operations."""

    def get(self, name: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read an agent prompt: `GET /v1/agent_prompts/{name}`, `params` in the query."""
        return self._call("agent_prompts.get", (name, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the agent prompts: `GET /v1/agent_prompts`, `params` in the query."""
        return self._call("agent_prompts.list", (), params, idempotency_key, headers, timeout)


class AlertRules(Resource):
    """The `alert_rules` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Add an alert rule: `POST /v1/alert_rules`, `params` in the body."""
        return self._call("alert_rules.create", (), params, idempotency_key, headers, timeout)

    def delete(self, alert_rule_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Delete an alert rule: `DELETE /v1/alert_rules/{alert_rule_id}`, `params` in the query."""
        return self._call("alert_rules.delete", (alert_rule_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the alert rules: `GET /v1/alert_rules`, `params` in the query."""
        return self._call("alert_rules.list", (), params, idempotency_key, headers, timeout)

    def preview(self, alert_rule_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Preview an alert's email: `GET /v1/alert_rules/{alert_rule_id}/preview`, `params` in the query."""
        return self._call("alert_rules.preview", (alert_rule_id, ), params, idempotency_key, headers, timeout)

    def update(self, alert_rule_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change an alert rule: `PATCH /v1/alert_rules/{alert_rule_id}`, `params` in the body."""
        return self._call("alert_rules.update", (alert_rule_id, ), params, idempotency_key, headers, timeout)


class ApiLogs(Resource):
    """The `api_logs` operations."""

    def get(self, request_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read an API request: `GET /v1/request_logs/{request_id}`, `params` in the query."""
        return self._call("api_logs.get", (request_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List API requests: `GET /v1/request_logs`, `params` in the query."""
        return self._call("api_logs.list", (), params, idempotency_key, headers, timeout)


class AssistantActions(Resource):
    """The `assistant_actions` operations."""

    def confirm(self, action_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Confirm a proposed action: `POST /v1/assistant/actions/{action_id}/confirm`, `params` in the body."""
        return self._call("assistant_actions.confirm", (action_id, ), params, idempotency_key, headers, timeout)

    def reject(self, action_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Reject a proposed action: `POST /v1/assistant/actions/{action_id}/reject`, `params` in the body."""
        return self._call("assistant_actions.reject", (action_id, ), params, idempotency_key, headers, timeout)


class AttestationMeasurements(Resource):
    """The `attestation_measurements` operations."""

    def create(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Register platform software for Level 2: `POST /v1/systems/{system_id}/attestation_measurements`, `params` in the body."""
        return self._call("attestation_measurements.create", (system_id, ), params, idempotency_key, headers, timeout)

    def delete(self, system_id: str, measurement_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Remove platform software for Level 2: `DELETE /v1/systems/{system_id}/attestation_measurements/{measurement_id}`, `params` in the query."""
        return self._call("attestation_measurements.delete", (system_id, measurement_id, ), params, idempotency_key, headers, timeout)

    def list(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List platform software for Level 2: `GET /v1/systems/{system_id}/attestation_measurements`, `params` in the query."""
        return self._call("attestation_measurements.list", (system_id, ), params, idempotency_key, headers, timeout)


class Attestations(Resource):
    """The `attestations` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Send Level 2 proof ahead: `POST /v1/certificates/attestations`, `params` in the body."""
        return self._call("attestations.create", (), params, idempotency_key, headers, timeout)


class Badge(Resource):
    """The `badge` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the badge: `GET /v1/badge`, `params` in the query."""
        return self._call("badge.get", (), params, idempotency_key, headers, timeout)

    def status(self, badge_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a badge's live state: `GET /v1/public/badges/{badge_id}`, `params` in the query."""
        return self._call("badge.status", (badge_id, ), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the badge: `PATCH /v1/badge`, `params` in the body."""
        return self._call("badge.update", (), params, idempotency_key, headers, timeout)


class Billing(Resource):
    """The `billing` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read billing and plan: `GET /v1/billing`, `params` in the query."""
        return self._call("billing.get", (), params, idempotency_key, headers, timeout)


class BillingActivity(Resource):
    """The `billing_activity` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List changes to billing: `GET /v1/billing/activity`, `params` in the query."""
        return self._call("billing_activity.list", (), params, idempotency_key, headers, timeout)


class CertificateLog(Resource):
    """The `certificate_log` operations."""

    def consistency_proof(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Prove the log only grew: `GET /v1/public/certificate_log/proofs/consistency`, `params` in the query."""
        return self._call("certificate_log.consistency_proof", (), params, idempotency_key, headers, timeout)

    def get(self, index: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a log entry: `GET /v1/public/certificate_log/entries/{index}`, `params` in the query."""
        return self._call("certificate_log.get", (index, ), params, idempotency_key, headers, timeout)

    def head(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the signed tree head: `GET /v1/public/certificate_log/head`, `params` in the query."""
        return self._call("certificate_log.head", (), params, idempotency_key, headers, timeout)

    def inclusion_proof(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Prove an entry is in the log: `GET /v1/public/certificate_log/proofs/inclusion`, `params` in the query."""
        return self._call("certificate_log.inclusion_proof", (), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Search the certificate log: `GET /v1/public/certificate_log/entries`, `params` in the query."""
        return self._call("certificate_log.list", (), params, idempotency_key, headers, timeout)


class Certificates(Resource):
    """The `certificates` operations."""

    def attestation_nonce(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get an attestation nonce: `POST /v1/certificates/attestation_nonce`, `params` in the body."""
        return self._call("certificates.attestation_nonce", (), params, idempotency_key, headers, timeout)

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Request a certificate: `POST /v1/certificates`, `params` in the body."""
        return self._call("certificates.create", (), params, idempotency_key, headers, timeout)

    def download(self, certificate_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download a certificate: `GET /v1/certificates/{certificate_id}/chain`, `params` in the query."""
        return self._call("certificates.download", (certificate_id, ), params, idempotency_key, headers, timeout)

    def get(self, certificate_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a certificate: `GET /v1/certificates/{certificate_id}`, `params` in the query."""
        return self._call("certificates.get", (certificate_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List certificates: `GET /v1/certificates`, `params` in the query."""
        return self._call("certificates.list", (), params, idempotency_key, headers, timeout)

    def renew(self, certificate_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Renew a certificate: `POST /v1/certificates/{certificate_id}/renew`, `params` in the body."""
        return self._call("certificates.renew", (certificate_id, ), params, idempotency_key, headers, timeout)

    def revoke(self, certificate_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Revoke a certificate: `POST /v1/certificates/{certificate_id}/revoke`, `params` in the body."""
        return self._call("certificates.revoke", (certificate_id, ), params, idempotency_key, headers, timeout)


class CheckoutSessions(Resource):
    """The `checkout_sessions` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Start a checkout: `POST /v1/checkout_sessions`, `params` in the body."""
        return self._call("checkout_sessions.create", (), params, idempotency_key, headers, timeout)


class Classifications(Resource):
    """The `classifications` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Classify a text: `POST /v1/classifications`, `params` in the body."""
        return self._call("classifications.create", (), params, idempotency_key, headers, timeout)


class Compliance(Resource):
    """The `compliance` operations."""

    def export(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Export the checks: `GET /v1/compliance/export`, `params` in the query."""
        return self._call("compliance.export", (), params, idempotency_key, headers, timeout)

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the compliance center: `GET /v1/compliance`, `params` in the query."""
        return self._call("compliance.get", (), params, idempotency_key, headers, timeout)


class ComplianceAlerts(Resource):
    """The `compliance_alerts` operations."""

    def acknowledge(self, compliance_alert_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Acknowledge an alert: `POST /v1/compliance/alerts/{compliance_alert_id}/acknowledge`, `params` in the body."""
        return self._call("compliance_alerts.acknowledge", (compliance_alert_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List compliance alerts: `GET /v1/compliance/alerts`, `params` in the query."""
        return self._call("compliance_alerts.list", (), params, idempotency_key, headers, timeout)


class ComplianceChecks(Resource):
    """The `compliance_checks` operations."""

    def get(self, compliance_check_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a compliance check: `GET /v1/compliance/checks/{compliance_check_id}`, `params` in the query."""
        return self._call("compliance_checks.get", (compliance_check_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List compliance checks: `GET /v1/compliance/checks`, `params` in the query."""
        return self._call("compliance_checks.list", (), params, idempotency_key, headers, timeout)

    def run(self, compliance_check_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Run a compliance check: `POST /v1/compliance/checks/{compliance_check_id}/run`, `params` in the body."""
        return self._call("compliance_checks.run", (compliance_check_id, ), params, idempotency_key, headers, timeout)

    def update(self, compliance_check_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a compliance check: `PATCH /v1/compliance/checks/{compliance_check_id}`, `params` in the body."""
        return self._call("compliance_checks.update", (compliance_check_id, ), params, idempotency_key, headers, timeout)


class CompliancePacks(Resource):
    """The `compliance_packs` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List compliance packs: `GET /v1/compliance/packs`, `params` in the query."""
        return self._call("compliance_packs.list", (), params, idempotency_key, headers, timeout)

    def update(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Add or cancel the compliance pack: `PATCH /v1/compliance/packs/{system_id}`, `params` in the body."""
        return self._call("compliance_packs.update", (system_id, ), params, idempotency_key, headers, timeout)


class ComplianceTasks(Resource):
    """The `compliance_tasks` operations."""

    def close(self, compliance_task_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Close a compliance task: `POST /v1/compliance/tasks/{compliance_task_id}/close`, `params` in the body."""
        return self._call("compliance_tasks.close", (compliance_task_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List compliance tasks: `GET /v1/compliance/tasks`, `params` in the query."""
        return self._call("compliance_tasks.list", (), params, idempotency_key, headers, timeout)

    def update(self, compliance_task_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a compliance task: `PATCH /v1/compliance/tasks/{compliance_task_id}`, `params` in the body."""
        return self._call("compliance_tasks.update", (compliance_task_id, ), params, idempotency_key, headers, timeout)


class Connections(Resource):
    """The `connections` operations."""

    def disconnect(self, connection_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Disconnect Slack or Teams: `DELETE /v1/connections/{connection_id}`, `params` in the query."""
        return self._call("connections.disconnect", (connection_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the alert connections: `GET /v1/connections`, `params` in the query."""
        return self._call("connections.list", (), params, idempotency_key, headers, timeout)


class Conversations(Resource):
    """The `conversations` operations."""

    def ask(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Ask the assistant: `POST /v1/assistant/messages`, `params` in the body."""
        return self._call("conversations.ask", (), params, idempotency_key, headers, timeout)

    def delete(self, conversation_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Delete a conversation: `DELETE /v1/assistant/conversations/{conversation_id}`, `params` in the query."""
        return self._call("conversations.delete", (conversation_id, ), params, idempotency_key, headers, timeout)

    def get(self, conversation_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a conversation: `GET /v1/assistant/conversations/{conversation_id}`, `params` in the query."""
        return self._call("conversations.get", (conversation_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List your conversations: `GET /v1/assistant/conversations`, `params` in the query."""
        return self._call("conversations.list", (), params, idempotency_key, headers, timeout)

    def save(self, conversation_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Keep a conversation: `PUT /v1/assistant/conversations/{conversation_id}`, `params` in the body."""
        return self._call("conversations.save", (conversation_id, ), params, idempotency_key, headers, timeout)


class Credit(Resource):
    """The `credit` operations."""

    def buy(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Buy credit: `POST /v1/credit`, `params` in the body."""
        return self._call("credit.buy", (), params, idempotency_key, headers, timeout)


class DetectionMembership(Resource):
    """The `detection_membership` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the detection membership: `GET /v1/detection_membership`, `params` in the query."""
        return self._call("detection_membership.get", (), params, idempotency_key, headers, timeout)

    def join(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Join shared detection: `POST /v1/detection_membership/join`, `params` in the body."""
        return self._call("detection_membership.join", (), params, idempotency_key, headers, timeout)

    def leave(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Leave shared detection: `POST /v1/detection_membership/leave`, `params` in the body."""
        return self._call("detection_membership.leave", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the detection membership: `PATCH /v1/detection_membership`, `params` in the body."""
        return self._call("detection_membership.update", (), params, idempotency_key, headers, timeout)


class DetectionSettings(Resource):
    """The `detection_settings` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the detection settings: `GET /v1/settings/detection`, `params` in the query."""
        return self._call("detection_settings.get", (), params, idempotency_key, headers, timeout)


class DisclosureKits(Resource):
    """The `disclosure_kits` operations."""

    def assets(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download the label assets: `GET /v1/systems/{system_id}/disclosure_kit/assets`, `params` in the query."""
        return self._call("disclosure_kits.assets", (system_id, ), params, idempotency_key, headers, timeout)

    def get(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a disclosure kit: `GET /v1/systems/{system}/disclosure_kit`, `params` in the query."""
        return self._call("disclosure_kits.get", (system, ), params, idempotency_key, headers, timeout)

    def update(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a disclosure kit: `PATCH /v1/systems/{system}/disclosure_kit`, `params` in the body."""
        return self._call("disclosure_kits.update", (system, ), params, idempotency_key, headers, timeout)


class DisclosureLabels(Resource):
    """The `disclosure_labels` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the disclosure labels: `GET /v1/public/disclosure/labels`, `params` in the query."""
        return self._call("disclosure_labels.list", (), params, idempotency_key, headers, timeout)


class Domains(Resource):
    """The `domains` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Add a domain: `POST /v1/domains`, `params` in the body."""
        return self._call("domains.create", (), params, idempotency_key, headers, timeout)

    def delete(self, domain_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Remove a domain: `DELETE /v1/domains/{domain_id}`, `params` in the query."""
        return self._call("domains.delete", (domain_id, ), params, idempotency_key, headers, timeout)

    def get(self, domain_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a domain: `GET /v1/domains/{domain_id}`, `params` in the query."""
        return self._call("domains.get", (domain_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List domains: `GET /v1/domains`, `params` in the query."""
        return self._call("domains.list", (), params, idempotency_key, headers, timeout)

    def validate(self, domain_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Validate a domain now: `POST /v1/domains/{domain_id}/validate`, `params` in the body."""
        return self._call("domains.validate", (domain_id, ), params, idempotency_key, headers, timeout)


class Downloads(Resource):
    """The `downloads` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List downloads: `GET /v1/downloads`, `params` in the query."""
        return self._call("downloads.list", (), params, idempotency_key, headers, timeout)


class EnrolmentTokens(Resource):
    """The `enrolment_tokens` operations."""

    def create(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Create an enrolment token: `POST /v1/systems/{system}/enrolment_tokens`, `params` in the body."""
        return self._call("enrolment_tokens.create", (system, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List ACME and EST credentials: `GET /v1/enrolment_tokens`, `params` in the query."""
        return self._call("enrolment_tokens.list", (), params, idempotency_key, headers, timeout)

    def revoke(self, enrolment_token_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Revoke an ACME or EST credential: `POST /v1/enrolment_tokens/{enrolment_token_id}/revoke`, `params` in the body."""
        return self._call("enrolment_tokens.revoke", (enrolment_token_id, ), params, idempotency_key, headers, timeout)


class EventTypes(Resource):
    """The `event_types` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List event types: `GET /v1/event_types`, `params` in the query."""
        return self._call("event_types.list", (), params, idempotency_key, headers, timeout)


class Events(Resource):
    """The `events` operations."""

    def get(self, event_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read an event: `GET /v1/events/{event_id}`, `params` in the query."""
        return self._call("events.get", (event_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List events: `GET /v1/events`, `params` in the query."""
        return self._call("events.list", (), params, idempotency_key, headers, timeout)

    def stream(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Follow the live events: `GET /v1/realtime`, `params` in the query."""
        return self._call("events.stream", (), params, idempotency_key, headers, timeout)


class EvidencePacks(Resource):
    """The `evidence_packs` operations."""

    def compare(self, evidence_pack_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Compare two evidence packs: `GET /v1/evidence_packs/{evidence_pack_id}/compare`, `params` in the query."""
        return self._call("evidence_packs.compare", (evidence_pack_id, ), params, idempotency_key, headers, timeout)

    def compare_versions(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Compare two versions: `GET /v1/systems/{system_id}/evidence_packs/compare`, `params` in the query."""
        return self._call("evidence_packs.compare_versions", (system_id, ), params, idempotency_key, headers, timeout)

    def download(self, evidence_pack_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download an evidence pack: `GET /v1/evidence_packs/{evidence_pack_id}/download`, `params` in the query."""
        return self._call("evidence_packs.download", (evidence_pack_id, ), params, idempotency_key, headers, timeout)

    def generate(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Generate an evidence pack: `POST /v1/systems/{system}/evidence_packs/generate`, `params` in the body."""
        return self._call("evidence_packs.generate", (system, ), params, idempotency_key, headers, timeout)

    def get(self, evidence_pack_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get an evidence pack: `GET /v1/evidence_packs/{evidence_pack_id}`, `params` in the query."""
        return self._call("evidence_packs.get", (evidence_pack_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List evidence packs: `GET /v1/evidence_packs`, `params` in the query."""
        return self._call("evidence_packs.list", (), params, idempotency_key, headers, timeout)

    def list_versions(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List a system's evidence pack versions: `GET /v1/systems/{system}/evidence_packs`, `params` in the query."""
        return self._call("evidence_packs.list_versions", (system, ), params, idempotency_key, headers, timeout)

    def share(self, evidence_pack_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Share an evidence pack: `POST /v1/evidence_packs/{evidence_pack_id}/share`, `params` in the body."""
        return self._call("evidence_packs.share", (evidence_pack_id, ), params, idempotency_key, headers, timeout)


class EvidenceRecord(Resource):
    """The `evidence_record` operations."""

    def download(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download the basic evidence record: `GET /v1/systems/{system}/evidence_record/download`, `params` in the query."""
        return self._call("evidence_record.download", (system, ), params, idempotency_key, headers, timeout)

    def get(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the basic evidence record: `GET /v1/systems/{system}/evidence_record`, `params` in the query."""
        return self._call("evidence_record.get", (system, ), params, idempotency_key, headers, timeout)

    def share(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Share the basic evidence record: `POST /v1/systems/{system}/evidence_record/share`, `params` in the body."""
        return self._call("evidence_record.share", (system, ), params, idempotency_key, headers, timeout)


class EvidenceShares(Resource):
    """The `evidence_shares` operations."""

    def list(self, evidence_pack_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List shares: `GET /v1/evidence_packs/{evidence_pack_id}/shares`, `params` in the query."""
        return self._call("evidence_shares.list", (evidence_pack_id, ), params, idempotency_key, headers, timeout)

    def open(self, token: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download a shared evidence export: `GET /v1/public/shares/{token}`, `params` in the query."""
        return self._call("evidence_shares.open", (token, ), params, idempotency_key, headers, timeout)

    def revoke(self, evidence_pack_id: str, share_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Revoke a share: `POST /v1/evidence_packs/{evidence_pack_id}/shares/{share_id}/revoke`, `params` in the body."""
        return self._call("evidence_shares.revoke", (evidence_pack_id, share_id, ), params, idempotency_key, headers, timeout)

    def view(self, token: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a shared evidence export: `GET /v1/public/shares/{token}/view`, `params` in the query."""
        return self._call("evidence_shares.view", (token, ), params, idempotency_key, headers, timeout)


class ExternalSchemes(Resource):
    """The `external_schemes` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the external schemes: `GET /v1/external_schemes`, `params` in the query."""
        return self._call("external_schemes.list", (), params, idempotency_key, headers, timeout)

    def list_public(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the schemes widar reads: `GET /v1/public/external_schemes`, `params` in the query."""
        return self._call("external_schemes.list_public", (), params, idempotency_key, headers, timeout)


class HeldItems(Resource):
    """The `held_items` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List held work: `GET /v1/billing/held_items`, `params` in the query."""
        return self._call("held_items.list", (), params, idempotency_key, headers, timeout)


class HostedManifests(Resource):
    """The `hosted_manifests` operations."""

    def get(self, public_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Fetch a hosted manifest: `GET /v1/public/manifests/{public_id}`, `params` in the query."""
        return self._call("hosted_manifests.get", (public_id, ), params, idempotency_key, headers, timeout)


class InstallManifests(Resource):
    """The `install_manifests` operations."""

    def create(self, install_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Send a sidecar or self-hosted install's finished manifest for recovery: `POST /v1/installs/{install_id}/manifests`, `params` in the body."""
        return self._call("install_manifests.create", (install_id, ), params, idempotency_key, headers, timeout)


class InstallSignatures(Resource):
    """The `install_signatures` operations."""

    def create(self, install_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Sign a claim's digest for a sidecar or self-hosted install with its system's certificate: `POST /v1/installs/{install_id}/signatures`, `params` in the body."""
        return self._call("install_signatures.create", (install_id, ), params, idempotency_key, headers, timeout)


class Installs(Resource):
    """The `installs` operations."""

    def enrol(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Enrol a sidecar or a self-hosted install with an enrolment token: `POST /v1/installs/enrol`, `params` in the body."""
        return self._call("installs.enrol", (), params, idempotency_key, headers, timeout)

    def get(self, install_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get an install: `GET /v1/installs/{install_id}`, `params` in the query."""
        return self._call("installs.get", (install_id, ), params, idempotency_key, headers, timeout)

    def keys(self, install_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Fetch an install's watermark keys: `GET /v1/installs/{install_id}/keys`, `params` in the query."""
        return self._call("installs.keys", (install_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List installs: `GET /v1/installs`, `params` in the query."""
        return self._call("installs.list", (), params, idempotency_key, headers, timeout)

    def records(self, install_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Send an install's output records: `POST /v1/installs/{install_id}/records`, `params` in the body."""
        return self._call("installs.records", (install_id, ), params, idempotency_key, headers, timeout)

    def register(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Register a running install: `POST /v1/installs`, `params` in the body."""
        return self._call("installs.register", (), params, idempotency_key, headers, timeout)

    def report(self, install_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Report an install's usage: `POST /v1/installs/{install_id}/reports`, `params` in the body."""
        return self._call("installs.report", (install_id, ), params, idempotency_key, headers, timeout)


class InteropVerifications(Resource):
    """The `interop_verifications` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, content: Optional[bytes] = None, content_type: Optional[str] = None, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Check through the interoperable endpoint: `POST /v1/public/interop/verifications`. With `content`, the bytes are the body (as `content_type`) and `params` go in the query; without it, `params` are the JSON body."""
        return self._call("interop_verifications.create", (), params, idempotency_key, headers, timeout, content, content_type)


class Invites(Resource):
    """The `invites` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the pending invitations: `GET /v1/invites`, `params` in the query."""
        return self._call("invites.list", (), params, idempotency_key, headers, timeout)


class KeyCheck(Resource):
    """The `key_check` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Check a key: `GET /v1/key_check`, `params` in the query."""
        return self._call("key_check.get", (), params, idempotency_key, headers, timeout)


class Keys(Resource):
    """The `keys` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Create an API key: `POST /v1/keys`, `params` in the body."""
        return self._call("keys.create", (), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List API keys: `GET /v1/keys`, `params` in the query."""
        return self._call("keys.list", (), params, idempotency_key, headers, timeout)

    def revoke(self, key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Revoke an API key: `DELETE /v1/keys/{key_id}`, `params` in the query."""
        return self._call("keys.revoke", (key_id, ), params, idempotency_key, headers, timeout)

    def roll(self, key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Roll an API key: `POST /v1/keys/{key_id}/roll`, `params` in the body."""
        return self._call("keys.roll", (key_id, ), params, idempotency_key, headers, timeout)

    def update(self, key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change an API key: `PATCH /v1/keys/{key_id}`, `params` in the body."""
        return self._call("keys.update", (key_id, ), params, idempotency_key, headers, timeout)


class LegalEntity(Resource):
    """The `legal_entity` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the legal entity: `GET /v1/legal_entity`, `params` in the query."""
        return self._call("legal_entity.get", (), params, idempotency_key, headers, timeout)

    def submit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Submit the legal entity: `POST /v1/legal_entity/submit`, `params` in the body."""
        return self._call("legal_entity.submit", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the legal entity: `PATCH /v1/legal_entity`, `params` in the body."""
        return self._call("legal_entity.update", (), params, idempotency_key, headers, timeout)

    def withdraw(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Withdraw the legal entity: `POST /v1/legal_entity/withdraw`, `params` in the body."""
        return self._call("legal_entity.withdraw", (), params, idempotency_key, headers, timeout)


class LegalEntityMessages(Resource):
    """The `legal_entity_messages` operations."""

    def reply(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Reply to staff: `POST /v1/legal_entity/messages`, `params` in the body."""
        return self._call("legal_entity_messages.reply", (), params, idempotency_key, headers, timeout)


class Licensees(Resource):
    """The `licensees` operations."""

    def create(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Add a licensee record: `POST /v1/systems/{system_id}/licensees`, `params` in the body."""
        return self._call("licensees.create", (system_id, ), params, idempotency_key, headers, timeout)

    def list(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List licensee records: `GET /v1/systems/{system_id}/licensees`, `params` in the query."""
        return self._call("licensees.list", (system_id, ), params, idempotency_key, headers, timeout)


class Manifests(Resource):
    """The `manifests` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Send a manifest for recovery: `POST /v1/manifests`, `params` in the body."""
        return self._call("manifests.create", (), params, idempotency_key, headers, timeout)

    def download(self, manifest_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download a manifest: `GET /v1/manifests/{manifest_id}/c2pa`, `params` in the query."""
        return self._call("manifests.download", (manifest_id, ), params, idempotency_key, headers, timeout)

    def get(self, manifest_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a manifest: `GET /v1/manifests/{manifest_id}`, `params` in the query."""
        return self._call("manifests.get", (manifest_id, ), params, idempotency_key, headers, timeout)


class MarkRecords(Resource):
    """The `mark_records` operations."""

    def get(self, mark_record_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a mark record: `GET /v1/mark_records/{mark_record_id}`, `params` in the query."""
        return self._call("mark_records.get", (mark_record_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List mark records: `GET /v1/mark_records`, `params` in the query."""
        return self._call("mark_records.list", (), params, idempotency_key, headers, timeout)


class Marking(Resource):
    """The `marking` operations."""

    def export(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Export marking volume: `GET /v1/marking/export`, `params` in the query."""
        return self._call("marking.export", (), params, idempotency_key, headers, timeout)


class MarkingBatches(Resource):
    """The `marking_batches` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Sign many PDFs: `POST /v1/marking_batches`, `params` in the body."""
        return self._call("marking_batches.create", (), params, idempotency_key, headers, timeout)

    def download(self, marking_batch_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download a marking batch: `GET /v1/marking_batches/{marking_batch_id}/download`, `params` in the query."""
        return self._call("marking_batches.download", (marking_batch_id, ), params, idempotency_key, headers, timeout)

    def get(self, marking_batch_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a marking batch: `GET /v1/marking_batches/{marking_batch_id}`, `params` in the query."""
        return self._call("marking_batches.get", (marking_batch_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List batches: `GET /v1/marking_batches`, `params` in the query."""
        return self._call("marking_batches.list", (), params, idempotency_key, headers, timeout)


class MarkingFailures(Resource):
    """The `marking_failures` operations."""

    def get(self, failure_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a marking failure: `GET /v1/marking_failures/{failure_id}`, `params` in the query."""
        return self._call("marking_failures.get", (failure_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List marking failures: `GET /v1/marking_failures`, `params` in the query."""
        return self._call("marking_failures.list", (), params, idempotency_key, headers, timeout)

    def resolve(self, marking_failure_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Resolve a marking failure: `POST /v1/marking_failures/{marking_failure_id}/resolve`, `params` in the body."""
        return self._call("marking_failures.resolve", (marking_failure_id, ), params, idempotency_key, headers, timeout)


class MarkingStats(Resource):
    """The `marking_stats` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read marking statistics: `GET /v1/marking/stats`, `params` in the query."""
        return self._call("marking_stats.get", (), params, idempotency_key, headers, timeout)


class Markings(Resource):
    """The `markings` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, content: Optional[bytes] = None, content_type: Optional[str] = None, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Mark a file: `POST /v1/markings`. With `content`, the bytes are the body (as `content_type`) and `params` go in the query; without it, `params` are the JSON body."""
        return self._call("markings.create", (), params, idempotency_key, headers, timeout, content, content_type)


class McpServer(Resource):
    """The `mcp_server` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the MCP server's connection: `GET /v1/mcp_server`, `params` in the query."""
        return self._call("mcp_server.get", (), params, idempotency_key, headers, timeout)


class MemberListing(Resource):
    """The `member_listing` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the member listing: `GET /v1/member_listing`, `params` in the query."""
        return self._call("member_listing.get", (), params, idempotency_key, headers, timeout)

    def publish(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Publish the listing: `POST /v1/member_listing/publish`, `params` in the body."""
        return self._call("member_listing.publish", (), params, idempotency_key, headers, timeout)

    def submit(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Submit the listing: `POST /v1/member_listing/submit`, `params` in the body."""
        return self._call("member_listing.submit", (), params, idempotency_key, headers, timeout)

    def unpublish(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Unpublish the listing: `POST /v1/member_listing/unpublish`, `params` in the body."""
        return self._call("member_listing.unpublish", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the member listing: `PATCH /v1/member_listing`, `params` in the body."""
        return self._call("member_listing.update", (), params, idempotency_key, headers, timeout)

    def withdraw(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Withdraw from review: `POST /v1/member_listing/withdraw`, `params` in the body."""
        return self._call("member_listing.withdraw", (), params, idempotency_key, headers, timeout)


class MemberSignIns(Resource):
    """The `member_sign_ins` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List how members sign in: `GET /v1/members/sign_ins`, `params` in the query."""
        return self._call("member_sign_ins.list", (), params, idempotency_key, headers, timeout)


class Members(Resource):
    """The `members` operations."""

    def get(self, slug: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a member listing: `GET /v1/public/members/{slug}`, `params` in the query."""
        return self._call("members.get", (slug, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the member directory: `GET /v1/public/members`, `params` in the query."""
        return self._call("members.list", (), params, idempotency_key, headers, timeout)


class Overview(Resource):
    """The `overview` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the overview: `GET /v1/overview`, `params` in the query."""
        return self._call("overview.get", (), params, idempotency_key, headers, timeout)


class PartnerBrand(Resource):
    """The `partner_brand` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read your brand and contract: `GET /v1/partner/brand`, `params` in the query."""
        return self._call("partner_brand.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Set your brand: `PATCH /v1/partner/brand`, `params` in the body."""
        return self._call("partner_brand.update", (), params, idempotency_key, headers, timeout)


class PartnerRevenueShare(Resource):
    """The `partner_revenue_share` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read your revenue share: `GET /v1/partner/revenue_share`, `params` in the query."""
        return self._call("partner_revenue_share.get", (), params, idempotency_key, headers, timeout)

    def statement(self, period: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download a statement: `GET /v1/partner/revenue_share/{period}/statement`, `params` in the query."""
        return self._call("partner_revenue_share.statement", (period, ), params, idempotency_key, headers, timeout)


class PartnerWorkspaces(Resource):
    """The `partner_workspaces` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Add an end customer: `POST /v1/partner/workspaces`, `params` in the body."""
        return self._call("partner_workspaces.create", (), params, idempotency_key, headers, timeout)

    def get(self, workspace_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read an end customer: `GET /v1/partner/workspaces/{workspace_id}`, `params` in the query."""
        return self._call("partner_workspaces.get", (workspace_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List your end customers: `GET /v1/partner/workspaces`, `params` in the query."""
        return self._call("partner_workspaces.list", (), params, idempotency_key, headers, timeout)

    def resume(self, workspace_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Resume an end customer: `POST /v1/partner/workspaces/{workspace_id}/resume`, `params` in the body."""
        return self._call("partner_workspaces.resume", (workspace_id, ), params, idempotency_key, headers, timeout)

    def suspend(self, workspace_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Suspend an end customer: `POST /v1/partner/workspaces/{workspace_id}/suspend`, `params` in the body."""
        return self._call("partner_workspaces.suspend", (workspace_id, ), params, idempotency_key, headers, timeout)


class Plan(Resource):
    """The `plan` operations."""

    def change(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the plan: `POST /v1/billing/plan`, `params` in the body."""
        return self._call("plan.change", (), params, idempotency_key, headers, timeout)

    def preview(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Preview a plan change: `GET /v1/billing/plan/preview`, `params` in the query."""
        return self._call("plan.preview", (), params, idempotency_key, headers, timeout)


class Plans(Resource):
    """The `plans` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the plans and prices: `GET /v1/plans`, `params` in the query."""
        return self._call("plans.list", (), params, idempotency_key, headers, timeout)


class PluginKeys(Resource):
    """The `plugin_keys` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Create a plugin key: `POST /v1/plugin_keys`, `params` in the body."""
        return self._call("plugin_keys.create", (), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List plugin keys: `GET /v1/plugin_keys`, `params` in the query."""
        return self._call("plugin_keys.list", (), params, idempotency_key, headers, timeout)

    def revoke(self, plugin_key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Revoke a plugin key: `POST /v1/plugin_keys/{plugin_key_id}/revoke`, `params` in the body."""
        return self._call("plugin_keys.revoke", (plugin_key_id, ), params, idempotency_key, headers, timeout)

    def roll(self, plugin_key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Roll a plugin key: `POST /v1/plugin_keys/{plugin_key_id}/roll`, `params` in the body."""
        return self._call("plugin_keys.roll", (plugin_key_id, ), params, idempotency_key, headers, timeout)


class Policies(Resource):
    """The `policies` operations."""

    def compare(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Compare two policy versions: `GET /v1/systems/{system}/policies/compare`, `params` in the query."""
        return self._call("policies.compare", (system, ), params, idempotency_key, headers, timeout)

    def create(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Draft a policy: `POST /v1/systems/{system}/policies`, `params` in the body."""
        return self._call("policies.create", (system, ), params, idempotency_key, headers, timeout)

    def discard(self, policy_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Discard a policy draft: `DELETE /v1/policies/{policy_id}`, `params` in the query."""
        return self._call("policies.discard", (policy_id, ), params, idempotency_key, headers, timeout)

    def get(self, policie_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a policy version: `GET /v1/policies/{policie_id}`, `params` in the query."""
        return self._call("policies.get", (policie_id, ), params, idempotency_key, headers, timeout)

    def list(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List a system's policies: `GET /v1/systems/{system}/policies`, `params` in the query."""
        return self._call("policies.list", (system, ), params, idempotency_key, headers, timeout)

    def publish(self, policy_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Publish a policy: `POST /v1/policies/{policy_id}/publish`, `params` in the body."""
        return self._call("policies.publish", (policy_id, ), params, idempotency_key, headers, timeout)

    def update(self, policy_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Edit a policy draft: `PATCH /v1/policies/{policy_id}`, `params` in the body."""
        return self._call("policies.update", (policy_id, ), params, idempotency_key, headers, timeout)


class PublicVerifications(Resource):
    """The `public_verifications` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, content: Optional[bytes] = None, content_type: Optional[str] = None, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Check a file: `POST /v1/public/verifications`. With `content`, the bytes are the body (as `content_type`) and `params` go in the query; without it, `params` are the JSON body."""
        return self._call("public_verifications.create", (), params, idempotency_key, headers, timeout, content, content_type)

    def feedback(self, verification_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Report a wrong result: `POST /v1/public/verifications/{verification_id}/feedback`, `params` in the body."""
        return self._call("public_verifications.feedback", (verification_id, ), params, idempotency_key, headers, timeout)

    def result(self, verification_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a signed result: `GET /v1/public/verifications/{verification_id}/result`, `params` in the query."""
        return self._call("public_verifications.result", (verification_id, ), params, idempotency_key, headers, timeout)


class PublicVerifyPages(Resource):
    """The `public_verify_pages` operations."""

    def get(self, slug: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a verify page: `GET /v1/public/verify_pages/{slug}`, `params` in the query."""
        return self._call("public_verify_pages.get", (slug, ), params, idempotency_key, headers, timeout)


class Realtime(Resource):
    """The `realtime` operations."""

    def create_token(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Mint a realtime token: `POST /v1/realtime/tokens`, `params` in the body."""
        return self._call("realtime.create_token", (), params, idempotency_key, headers, timeout)


class Receipts(Resource):
    """The `receipts` operations."""

    def download(self, receipt_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download a receipt: `GET /v1/receipts/{receipt_id}/file`, `params` in the query."""
        return self._call("receipts.download", (receipt_id, ), params, idempotency_key, headers, timeout)

    def get(self, receipt_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a receipt: `GET /v1/receipts/{receipt_id}`, `params` in the query."""
        return self._call("receipts.get", (receipt_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List receipts: `GET /v1/receipts`, `params` in the query."""
        return self._call("receipts.list", (), params, idempotency_key, headers, timeout)


class Recover(Resource):
    """The `recover` operations."""

    def algorithms(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the soft binding algorithms: `GET /c2pa/softbinding/services/supportedAlgorithms`, `params` in the query."""
        return self._call("recover.algorithms", (), params, idempotency_key, headers, timeout)

    def by_binding(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Recover a credential from a binding: `POST /c2pa/softbinding/matches/byBinding`, `params` in the body."""
        return self._call("recover.by_binding", (), params, idempotency_key, headers, timeout)

    def by_binding_query(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Find manifests by a soft binding value: `GET /c2pa/softbinding/matches/byBinding`, `params` in the query."""
        return self._call("recover.by_binding_query", (), params, idempotency_key, headers, timeout)

    def by_content(self, params: Optional[Mapping[str, Any]] = None, *, content: Optional[bytes] = None, content_type: Optional[str] = None, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Recover a credential from a file: `POST /c2pa/softbinding/matches/byContent`. With `content`, the bytes are the body (as `content_type`) and `params` go in the query; without it, `params` are the JSON body."""
        return self._call("recover.by_content", (), params, idempotency_key, headers, timeout, content, content_type)

    def manifest(self, manifestId: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a recovered manifest: `GET /c2pa/softbinding/manifests/{manifestId}`, `params` in the query."""
        return self._call("recover.manifest", (manifestId, ), params, idempotency_key, headers, timeout)


class RenewalAgents(Resource):
    """The `renewal_agents` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List renewal daemons: `GET /v1/renewal_agents`, `params` in the query."""
        return self._call("renewal_agents.list", (), params, idempotency_key, headers, timeout)


class RouteReports(Resource):
    """The `route_reports` operations."""

    def create(self, route_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Report a route's day: `POST /v1/routes/{route_id}/reports`, `params` in the body."""
        return self._call("route_reports.create", (route_id, ), params, idempotency_key, headers, timeout)


class Routes(Resource):
    """The `routes` operations."""

    def capability_record(self, workspace: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a capability record: `GET /v1/public/routes/{workspace}`, `params` in the query."""
        return self._call("routes.capability_record", (workspace, ), params, idempotency_key, headers, timeout)

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Add a route: `POST /v1/routes`, `params` in the body."""
        return self._call("routes.create", (), params, idempotency_key, headers, timeout)

    def delete(self, route_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Remove a route: `DELETE /v1/routes/{route_id}`, `params` in the query."""
        return self._call("routes.delete", (route_id, ), params, idempotency_key, headers, timeout)

    def eligible(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Find eligible routes: `GET /v1/routes/eligible`, `params` in the query."""
        return self._call("routes.eligible", (), params, idempotency_key, headers, timeout)

    def export(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Export routes: `GET /v1/routes/export`, `params` in the query."""
        return self._call("routes.export", (), params, idempotency_key, headers, timeout)

    def get(self, route_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a route: `GET /v1/routes/{route_id}`, `params` in the query."""
        return self._call("routes.get", (route_id, ), params, idempotency_key, headers, timeout)

    def import_(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Import routes: `POST /v1/routes/import`, `params` in the body."""
        return self._call("routes.import", (), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List routes: `GET /v1/routes`, `params` in the query."""
        return self._call("routes.list", (), params, idempotency_key, headers, timeout)

    def update(self, route_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a route: `PATCH /v1/routes/{route_id}`, `params` in the body."""
        return self._call("routes.update", (route_id, ), params, idempotency_key, headers, timeout)

    def verify(self, route_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Verify a route: `POST /v1/routes/{route_id}/verify`, `params` in the body."""
        return self._call("routes.verify", (route_id, ), params, idempotency_key, headers, timeout)


class SalesMeetings(Resource):
    """The `sales_meetings` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List meetings with sales: `GET /v1/sales_meetings`, `params` in the query."""
        return self._call("sales_meetings.list", (), params, idempotency_key, headers, timeout)

    def slots(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List times to meet sales: `GET /v1/sales_meetings/slots`, `params` in the query."""
        return self._call("sales_meetings.slots", (), params, idempotency_key, headers, timeout)


class Search(Resource):
    """The `search` operations."""

    def query(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Search the workspace: `GET /v1/search`, `params` in the query."""
        return self._call("search.query", (), params, idempotency_key, headers, timeout)


class SettingsCertificates(Resource):
    """The `settings_certificates` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the certificate settings: `GET /v1/settings/certificates`, `params` in the query."""
        return self._call("settings_certificates.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the certificate settings: `PATCH /v1/settings/certificates`, `params` in the body."""
        return self._call("settings_certificates.update", (), params, idempotency_key, headers, timeout)


class SettingsClassify(Resource):
    """The `settings_classify` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the classifier defaults: `GET /v1/settings/classify`, `params` in the query."""
        return self._call("settings_classify.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the classifier defaults: `PATCH /v1/settings/classify`, `params` in the body."""
        return self._call("settings_classify.update", (), params, idempotency_key, headers, timeout)


class SettingsData(Resource):
    """The `settings_data` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the data settings: `GET /v1/settings/data`, `params` in the query."""
        return self._call("settings_data.get", (), params, idempotency_key, headers, timeout)


class SettingsDisclose(Resource):
    """The `settings_disclose` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the disclosure defaults: `GET /v1/settings/disclose`, `params` in the query."""
        return self._call("settings_disclose.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the disclosure defaults: `PATCH /v1/settings/disclose`, `params` in the body."""
        return self._call("settings_disclose.update", (), params, idempotency_key, headers, timeout)


class SettingsDocuments(Resource):
    """The `settings_documents` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the document signing settings: `GET /v1/settings/documents`, `params` in the query."""
        return self._call("settings_documents.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the document signing settings: `PATCH /v1/settings/documents`, `params` in the body."""
        return self._call("settings_documents.update", (), params, idempotency_key, headers, timeout)


class SettingsGeneral(Resource):
    """The `settings_general` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the general settings: `GET /v1/settings/general`, `params` in the query."""
        return self._call("settings_general.get", (), params, idempotency_key, headers, timeout)


class SettingsMarking(Resource):
    """The `settings_marking` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the marking defaults: `GET /v1/settings/marking`, `params` in the query."""
        return self._call("settings_marking.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the marking defaults: `PATCH /v1/settings/marking`, `params` in the body."""
        return self._call("settings_marking.update", (), params, idempotency_key, headers, timeout)


class SettingsNotifications(Resource):
    """The `settings_notifications` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the notice defaults: `GET /v1/settings/notifications`, `params` in the query."""
        return self._call("settings_notifications.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a notice default: `PATCH /v1/settings/notifications`, `params` in the body."""
        return self._call("settings_notifications.update", (), params, idempotency_key, headers, timeout)


class SettingsSecurity(Resource):
    """The `settings_security` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the sign-in settings: `GET /v1/settings/security`, `params` in the query."""
        return self._call("settings_security.get", (), params, idempotency_key, headers, timeout)

    def test(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Test single sign-on: `POST /v1/settings/security/test`, `params` in the body."""
        return self._call("settings_security.test", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the sign-in settings: `PATCH /v1/settings/security`, `params` in the body."""
        return self._call("settings_security.update", (), params, idempotency_key, headers, timeout)


class SettingsUses(Resource):
    """The `settings_uses` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the workspace's uses: `GET /v1/settings/uses`, `params` in the query."""
        return self._call("settings_uses.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the workspace's uses: `PATCH /v1/settings/uses`, `params` in the body."""
        return self._call("settings_uses.update", (), params, idempotency_key, headers, timeout)


class SettingsVerifyPages(Resource):
    """The `settings_verify_pages` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the verify page defaults: `GET /v1/settings/verify_pages`, `params` in the query."""
        return self._call("settings_verify_pages.get", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the verify page defaults: `PATCH /v1/settings/verify_pages`, `params` in the body."""
        return self._call("settings_verify_pages.update", (), params, idempotency_key, headers, timeout)


class Setup(Resource):
    """The `setup` operations."""

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Answer a setup step: `PATCH /v1/setup`, `params` in the body."""
        return self._call("setup.update", (), params, idempotency_key, headers, timeout)


class SetupSteps(Resource):
    """The `setup_steps` operations."""

    def dismiss(self, step: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Dismiss a setup step: `POST /v1/overview/setup/{step}/dismiss`, `params` in the body."""
        return self._call("setup_steps.dismiss", (step, ), params, idempotency_key, headers, timeout)

    def restore(self, step: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Bring back a setup step: `POST /v1/overview/setup/{step}/restore`, `params` in the body."""
        return self._call("setup_steps.restore", (step, ), params, idempotency_key, headers, timeout)


class SharedResults(Resource):
    """The `shared_results` operations."""

    def get(self, slug: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a shared result: `GET /v1/public/shared_results/{slug}`, `params` in the query."""
        return self._call("shared_results.get", (slug, ), params, idempotency_key, headers, timeout)


class Signatures(Resource):
    """The `signatures` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Sign a digest: `POST /v1/signatures`, `params` in the body."""
        return self._call("signatures.create", (), params, idempotency_key, headers, timeout)


class SignedDocuments(Resource):
    """The `signed_documents` operations."""

    def get(self, signed_document_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a signed document: `GET /v1/signed_documents/{signed_document_id}`, `params` in the query."""
        return self._call("signed_documents.get", (signed_document_id, ), params, idempotency_key, headers, timeout)


class SigningLog(Resource):
    """The `signing_log` operations."""

    def export(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Export the signing log: `GET /v1/signing_log/export`, `params` in the query."""
        return self._call("signing_log.export", (), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the signing log: `GET /v1/signing_log`, `params` in the query."""
        return self._call("signing_log.list", (), params, idempotency_key, headers, timeout)


class Signups(Resource):
    """The `signups` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Sign up: `POST /v1/signups`, `params` in the body."""
        return self._call("signups.create", (), params, idempotency_key, headers, timeout)

    def verify(self, signup_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Verify a sign-up: `POST /v1/signups/{signup_id}/verify`, `params` in the body."""
        return self._call("signups.verify", (signup_id, ), params, idempotency_key, headers, timeout)


class Sso(Resource):
    """The `sso` operations."""

    def discover(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Find how an email signs in: `GET /v1/sso/discover`, `params` in the query."""
        return self._call("sso.discover", (), params, idempotency_key, headers, timeout)

    def start(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Sign in with single sign-on: `POST /v1/sso/start`, `params` in the body."""
        return self._call("sso.start", (), params, idempotency_key, headers, timeout)


class SsoSignIns(Resource):
    """The `sso_sign_ins` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List single sign-on attempts: `GET /v1/settings/security/sign_ins`, `params` in the query."""
        return self._call("sso_sign_ins.list", (), params, idempotency_key, headers, timeout)


class SupportTickets(Resource):
    """The `support_tickets` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Open a support ticket: `POST /v1/support/tickets`, `params` in the body."""
        return self._call("support_tickets.create", (), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List your support tickets: `GET /v1/support/tickets`, `params` in the query."""
        return self._call("support_tickets.list", (), params, idempotency_key, headers, timeout)


class Systems(Resource):
    """The `systems` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Create a system: `POST /v1/systems`, `params` in the body."""
        return self._call("systems.create", (), params, idempotency_key, headers, timeout)

    def get(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a system: `GET /v1/systems/{system_id}`, `params` in the query."""
        return self._call("systems.get", (system_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List systems: `GET /v1/systems`, `params` in the query."""
        return self._call("systems.list", (), params, idempotency_key, headers, timeout)

    def retire(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Retire a system: `POST /v1/systems/{system_id}/retire`, `params` in the body."""
        return self._call("systems.retire", (system_id, ), params, idempotency_key, headers, timeout)

    def submit_validation(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Submit a system for validation: `POST /v1/systems/{system_id}/submit_validation`, `params` in the body."""
        return self._call("systems.submit_validation", (system_id, ), params, idempotency_key, headers, timeout)

    def update(self, system_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a system: `PATCH /v1/systems/{system_id}`, `params` in the body."""
        return self._call("systems.update", (system_id, ), params, idempotency_key, headers, timeout)


class TestRuns(Resource):
    """The `test_runs` operations."""

    def create(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Start a test run: `POST /v1/systems/{system}/test_runs`, `params` in the body."""
        return self._call("test_runs.create", (system, ), params, idempotency_key, headers, timeout)

    def get(self, test_run_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a test run: `GET /v1/test_runs/{test_run_id}`, `params` in the query."""
        return self._call("test_runs.get", (test_run_id, ), params, idempotency_key, headers, timeout)

    def list(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List test runs: `GET /v1/systems/{system}/test_runs`, `params` in the query."""
        return self._call("test_runs.list", (system, ), params, idempotency_key, headers, timeout)


class TestTriggers(Resource):
    """The `test_triggers` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Trigger a sample event: `POST /v1/test_triggers`, `params` in the body."""
        return self._call("test_triggers.create", (), params, idempotency_key, headers, timeout)


class TimestampAuthority(Resource):
    """The `timestamp_authority` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the timestamp endpoint: `GET /v1/timestamp_authority`, `params` in the query."""
        return self._call("timestamp_authority.get", (), params, idempotency_key, headers, timeout)


class Timestamps(Resource):
    """The `timestamps` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Timestamp a hash: a classical token, a post-quantum one, or both: `POST /v1/timestamps`, `params` in the body."""
        return self._call("timestamps.create", (), params, idempotency_key, headers, timeout)

    def get(self, timestamp_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a timestamp: `GET /v1/timestamps/{timestamp_id}`, `params` in the query."""
        return self._call("timestamps.get", (timestamp_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List timestamps: `GET /v1/timestamps`, `params` in the query."""
        return self._call("timestamps.list", (), params, idempotency_key, headers, timeout)

    def token(self, timestamp_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Download a timestamp token: `GET /v1/timestamps/{timestamp_id}/token`, `params` in the query."""
        return self._call("timestamps.token", (timestamp_id, ), params, idempotency_key, headers, timeout)

    def verify(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Verify a timestamp token against widar's roots: `POST /v1/timestamps/verify`, `params` in the body."""
        return self._call("timestamps.verify", (), params, idempotency_key, headers, timeout)


class TrustPage(Resource):
    """The `trust_page` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the trust page: `GET /v1/trust_page`, `params` in the query."""
        return self._call("trust_page.get", (), params, idempotency_key, headers, timeout)

    def publish(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Publish the trust page: `POST /v1/trust_page/publish`, `params` in the body."""
        return self._call("trust_page.publish", (), params, idempotency_key, headers, timeout)

    def unpublish(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Unpublish the trust page: `POST /v1/trust_page/unpublish`, `params` in the body."""
        return self._call("trust_page.unpublish", (), params, idempotency_key, headers, timeout)

    def update(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change the trust page: `PATCH /v1/trust_page`, `params` in the body."""
        return self._call("trust_page.update", (), params, idempotency_key, headers, timeout)


class TrustPages(Resource):
    """The `trust_pages` operations."""

    def get(self, slug: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read a trust page: `GET /v1/public/trust_pages/{slug}`, `params` in the query."""
        return self._call("trust_pages.get", (slug, ), params, idempotency_key, headers, timeout)


class TsaCertificates(Resource):
    """The `tsa_certificates` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the TSA certificates: `GET /v1/tsa_certificates`, `params` in the query."""
        return self._call("tsa_certificates.list", (), params, idempotency_key, headers, timeout)


class TsaCredentials(Resource):
    """The `tsa_credentials` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Create a TSA credential: `POST /v1/tsa_credentials`, `params` in the body."""
        return self._call("tsa_credentials.create", (), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List TSA credentials: `GET /v1/tsa_credentials`, `params` in the query."""
        return self._call("tsa_credentials.list", (), params, idempotency_key, headers, timeout)

    def revoke(self, tsa_credential_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Revoke a TSA credential: `POST /v1/tsa_credentials/{tsa_credential_id}/revoke`, `params` in the body."""
        return self._call("tsa_credentials.revoke", (tsa_credential_id, ), params, idempotency_key, headers, timeout)


class UpgradeRequests(Resource):
    """The `upgrade_requests` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List upgrade requests: `GET /v1/upgrade_requests`, `params` in the query."""
        return self._call("upgrade_requests.list", (), params, idempotency_key, headers, timeout)


class Uploads(Resource):
    """The `uploads` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Upload files: `POST /v1/uploads`, `params` in the body."""
        return self._call("uploads.create", (), params, idempotency_key, headers, timeout)

    def get(self, upload_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read an upload: `GET /v1/uploads/{upload_id}`, `params` in the query."""
        return self._call("uploads.get", (upload_id, ), params, idempotency_key, headers, timeout)


class Usage(Resource):
    """The `usage` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read usage: `GET /v1/usage`, `params` in the query."""
        return self._call("usage.get", (), params, idempotency_key, headers, timeout)


class Verifications(Resource):
    """The `verifications` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, content: Optional[bytes] = None, content_type: Optional[str] = None, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Verify a file: `POST /v1/verifications`. With `content`, the bytes are the body (as `content_type`) and `params` go in the query; without it, `params` are the JSON body."""
        return self._call("verifications.create", (), params, idempotency_key, headers, timeout, content, content_type)

    def export(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Export verifications: `GET /v1/verifications/export`, `params` in the query."""
        return self._call("verifications.export", (), params, idempotency_key, headers, timeout)

    def get(self, verification_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a verification: `GET /v1/verifications/{verification_id}`, `params` in the query."""
        return self._call("verifications.get", (verification_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List verifications: `GET /v1/verifications`, `params` in the query."""
        return self._call("verifications.list", (), params, idempotency_key, headers, timeout)

    def result(self, verification_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get the signed result: `GET /v1/verifications/{verification_id}/result`, `params` in the query."""
        return self._call("verifications.result", (verification_id, ), params, idempotency_key, headers, timeout)

    def share(self, verification_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Share a result: `POST /v1/verifications/{verification_id}/share`, `params` in the body."""
        return self._call("verifications.share", (verification_id, ), params, idempotency_key, headers, timeout)

    def unshare(self, verification_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Stop sharing a verification's result: `DELETE /v1/verifications/{verification_id}/share`, `params` in the query."""
        return self._call("verifications.unshare", (verification_id, ), params, idempotency_key, headers, timeout)

    def update(self, verification_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a verification's notes: `PATCH /v1/verifications/{verification_id}`, `params` in the body."""
        return self._call("verifications.update", (verification_id, ), params, idempotency_key, headers, timeout)


class VerifyPageFeedback(Resource):
    """The `verify_page_feedback` operations."""

    def list(self, verify_page_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List reports of a wrong result: `GET /v1/verify_pages/{verify_page_id}/feedback`, `params` in the query."""
        return self._call("verify_page_feedback.list", (verify_page_id, ), params, idempotency_key, headers, timeout)

    def review(self, verify_page_id: str, feedback_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Mark a report reviewed: `POST /v1/verify_pages/{verify_page_id}/feedback/{feedback_id}/review`, `params` in the body."""
        return self._call("verify_page_feedback.review", (verify_page_id, feedback_id, ), params, idempotency_key, headers, timeout)


class VerifyPages(Resource):
    """The `verify_pages` operations."""

    def check(self, slug: str, params: Optional[Mapping[str, Any]] = None, *, content: Optional[bytes] = None, content_type: Optional[str] = None, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Check against a verify page: `POST /v1/public/verify_pages/{slug}/verifications`. With `content`, the bytes are the body (as `content_type`) and `params` go in the query; without it, `params` are the JSON body."""
        return self._call("verify_pages.check", (slug, ), params, idempotency_key, headers, timeout, content, content_type)

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Create a system's verify page: `POST /v1/verify_pages`, `params` in the body."""
        return self._call("verify_pages.create", (), params, idempotency_key, headers, timeout)

    def get(self, verify_page_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a verify page: `GET /v1/verify_pages/{verify_page_id}`, `params` in the query."""
        return self._call("verify_pages.get", (verify_page_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List verify pages: `GET /v1/verify_pages`, `params` in the query."""
        return self._call("verify_pages.list", (), params, idempotency_key, headers, timeout)

    def publish(self, verify_page_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Publish a verify page: `POST /v1/verify_pages/{verify_page_id}/publish`, `params` in the body."""
        return self._call("verify_pages.publish", (verify_page_id, ), params, idempotency_key, headers, timeout)

    def unpublish(self, verify_page_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Unpublish a verify page: `POST /v1/verify_pages/{verify_page_id}/unpublish`, `params` in the body."""
        return self._call("verify_pages.unpublish", (verify_page_id, ), params, idempotency_key, headers, timeout)

    def update(self, verify_page_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a verify page: `PATCH /v1/verify_pages/{verify_page_id}`, `params` in the body."""
        return self._call("verify_pages.update", (verify_page_id, ), params, idempotency_key, headers, timeout)


class WatermarkKeys(Resource):
    """The `watermark_keys` operations."""

    def get(self, watermark_key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a watermark key: `GET /v1/watermark_keys/{watermark_key_id}`, `params` in the query."""
        return self._call("watermark_keys.get", (watermark_key_id, ), params, idempotency_key, headers, timeout)

    def import_(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Import a key for attribution: `POST /v1/watermark_keys/import`, `params` in the body."""
        return self._call("watermark_keys.import", (), params, idempotency_key, headers, timeout)

    def import_registered(self, watermark_key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Move a registered key to attribution: `POST /v1/watermark_keys/{watermark_key_id}/import`, `params` in the body."""
        return self._call("watermark_keys.import_registered", (watermark_key_id, ), params, idempotency_key, headers, timeout)

    def list(self, system: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List a system's watermark keys: `GET /v1/systems/{system}/watermark_keys`, `params` in the query."""
        return self._call("watermark_keys.list", (system, ), params, idempotency_key, headers, timeout)

    def list_imported(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List registered and imported keys: `GET /v1/watermark_keys`, `params` in the query."""
        return self._call("watermark_keys.list_imported", (), params, idempotency_key, headers, timeout)

    def register(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Register a key for detection: `POST /v1/watermark_keys/register`, `params` in the body."""
        return self._call("watermark_keys.register", (), params, idempotency_key, headers, timeout)

    def reply(self, watermark_key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Reply to staff: `POST /v1/watermark_keys/{watermark_key_id}/messages`, `params` in the body."""
        return self._call("watermark_keys.reply", (watermark_key_id, ), params, idempotency_key, headers, timeout)

    def rotate(self, watermark_key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Rotate a watermark key: `POST /v1/watermark_keys/{watermark_key_id}/rotate`, `params` in the body."""
        return self._call("watermark_keys.rotate", (watermark_key_id, ), params, idempotency_key, headers, timeout)

    def send_material(self, watermark_key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Send the wrapped key: `POST /v1/watermark_keys/{watermark_key_id}/material`, `params` in the body."""
        return self._call("watermark_keys.send_material", (watermark_key_id, ), params, idempotency_key, headers, timeout)

    def withdraw(self, watermark_key_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Withdraw a key: `POST /v1/watermark_keys/{watermark_key_id}/withdraw`, `params` in the body."""
        return self._call("watermark_keys.withdraw", (watermark_key_id, ), params, idempotency_key, headers, timeout)


class WebhookDeliveries(Resource):
    """The `webhook_deliveries` operations."""

    def get(self, delivery_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a webhook delivery: `GET /v1/webhook_deliveries/{delivery_id}`, `params` in the query."""
        return self._call("webhook_deliveries.get", (delivery_id, ), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List webhook deliveries: `GET /v1/webhook_deliveries`, `params` in the query."""
        return self._call("webhook_deliveries.list", (), params, idempotency_key, headers, timeout)

    def resend(self, delivery_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Resend a delivery: `POST /v1/webhook_deliveries/{delivery_id}/resend`, `params` in the body."""
        return self._call("webhook_deliveries.resend", (delivery_id, ), params, idempotency_key, headers, timeout)


class WebhookInbox(Resource):
    """The `webhook_inbox` operations."""

    def clear(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Clear the webhook inbox: `DELETE /v1/webhook_inbox/requests`, `params` in the query."""
        return self._call("webhook_inbox.clear", (), params, idempotency_key, headers, timeout)

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the webhook inbox: `GET /v1/webhook_inbox`, `params` in the query."""
        return self._call("webhook_inbox.get", (), params, idempotency_key, headers, timeout)


class Webhooks(Resource):
    """The `webhooks` operations."""

    def create(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Create a webhook endpoint: `POST /v1/webhook_endpoints`, `params` in the body."""
        return self._call("webhooks.create", (), params, idempotency_key, headers, timeout)

    def delete(self, endpoint_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Delete a webhook endpoint: `DELETE /v1/webhook_endpoints/{endpoint_id}`, `params` in the query."""
        return self._call("webhooks.delete", (endpoint_id, ), params, idempotency_key, headers, timeout)

    def get(self, endpoint_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Get a webhook endpoint: `GET /v1/webhook_endpoints/{endpoint_id}`, `params` in the query."""
        return self._call("webhooks.get", (endpoint_id, ), params, idempotency_key, headers, timeout)

    def health(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read webhook health: `GET /v1/webhook_endpoints/health`, `params` in the query."""
        return self._call("webhooks.health", (), params, idempotency_key, headers, timeout)

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List webhook endpoints: `GET /v1/webhook_endpoints`, `params` in the query."""
        return self._call("webhooks.list", (), params, idempotency_key, headers, timeout)

    def public_key(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the webhook public key: `GET /v1/webhooks/public_key`, `params` in the query."""
        return self._call("webhooks.public_key", (), params, idempotency_key, headers, timeout)

    def recover(self, endpoint_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Resend missed deliveries: `POST /v1/webhook_endpoints/{endpoint_id}/recover`, `params` in the body."""
        return self._call("webhooks.recover", (endpoint_id, ), params, idempotency_key, headers, timeout)

    def roll_secret(self, endpoint_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Roll a webhook secret: `POST /v1/webhook_endpoints/{endpoint_id}/roll_secret`, `params` in the body."""
        return self._call("webhooks.roll_secret", (endpoint_id, ), params, idempotency_key, headers, timeout)

    def test(self, endpoint_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Send a test event: `POST /v1/webhook_endpoints/{endpoint_id}/test`, `params` in the body."""
        return self._call("webhooks.test", (endpoint_id, ), params, idempotency_key, headers, timeout)

    def update(self, endpoint_id: str, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Change a webhook endpoint: `PATCH /v1/webhook_endpoints/{endpoint_id}`, `params` in the body."""
        return self._call("webhooks.update", (endpoint_id, ), params, idempotency_key, headers, timeout)


class Workspace(Resource):
    """The `workspace` operations."""

    def get(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """Read the workspace: `GET /v1/workspace`, `params` in the query."""
        return self._call("workspace.get", (), params, idempotency_key, headers, timeout)


class WorkspaceMembers(Resource):
    """The `workspace_members` operations."""

    def list(self, params: Optional[Mapping[str, Any]] = None, *, idempotency_key: Optional[str] = None, headers: Optional[Mapping[str, str]] = None, timeout: Optional[float] = None) -> Any:
        """List the members: `GET /v1/members`, `params` in the query."""
        return self._call("workspace_members.list", (), params, idempotency_key, headers, timeout)


class Resources:
    """Every resource, one attribute each."""

    def _attach(self) -> None:
        self.access_requests = AccessRequests(self)
        self.accreditations = Accreditations(self)
        self.addons = Addons(self)
        self.agent_payments = AgentPayments(self)
        self.agent_prompts = AgentPrompts(self)
        self.alert_rules = AlertRules(self)
        self.api_logs = ApiLogs(self)
        self.assistant_actions = AssistantActions(self)
        self.attestation_measurements = AttestationMeasurements(self)
        self.attestations = Attestations(self)
        self.badge = Badge(self)
        self.billing = Billing(self)
        self.billing_activity = BillingActivity(self)
        self.certificate_log = CertificateLog(self)
        self.certificates = Certificates(self)
        self.checkout_sessions = CheckoutSessions(self)
        self.classifications = Classifications(self)
        self.compliance = Compliance(self)
        self.compliance_alerts = ComplianceAlerts(self)
        self.compliance_checks = ComplianceChecks(self)
        self.compliance_packs = CompliancePacks(self)
        self.compliance_tasks = ComplianceTasks(self)
        self.connections = Connections(self)
        self.conversations = Conversations(self)
        self.credit = Credit(self)
        self.detection_membership = DetectionMembership(self)
        self.detection_settings = DetectionSettings(self)
        self.disclosure_kits = DisclosureKits(self)
        self.disclosure_labels = DisclosureLabels(self)
        self.domains = Domains(self)
        self.downloads = Downloads(self)
        self.enrolment_tokens = EnrolmentTokens(self)
        self.event_types = EventTypes(self)
        self.events = Events(self)
        self.evidence_packs = EvidencePacks(self)
        self.evidence_record = EvidenceRecord(self)
        self.evidence_shares = EvidenceShares(self)
        self.external_schemes = ExternalSchemes(self)
        self.held_items = HeldItems(self)
        self.hosted_manifests = HostedManifests(self)
        self.install_manifests = InstallManifests(self)
        self.install_signatures = InstallSignatures(self)
        self.installs = Installs(self)
        self.interop_verifications = InteropVerifications(self)
        self.invites = Invites(self)
        self.key_check = KeyCheck(self)
        self.keys = Keys(self)
        self.legal_entity = LegalEntity(self)
        self.legal_entity_messages = LegalEntityMessages(self)
        self.licensees = Licensees(self)
        self.manifests = Manifests(self)
        self.mark_records = MarkRecords(self)
        self.marking = Marking(self)
        self.marking_batches = MarkingBatches(self)
        self.marking_failures = MarkingFailures(self)
        self.marking_stats = MarkingStats(self)
        self.markings = Markings(self)
        self.mcp_server = McpServer(self)
        self.member_listing = MemberListing(self)
        self.member_sign_ins = MemberSignIns(self)
        self.members = Members(self)
        self.overview = Overview(self)
        self.partner_brand = PartnerBrand(self)
        self.partner_revenue_share = PartnerRevenueShare(self)
        self.partner_workspaces = PartnerWorkspaces(self)
        self.plan = Plan(self)
        self.plans = Plans(self)
        self.plugin_keys = PluginKeys(self)
        self.policies = Policies(self)
        self.public_verifications = PublicVerifications(self)
        self.public_verify_pages = PublicVerifyPages(self)
        self.realtime = Realtime(self)
        self.receipts = Receipts(self)
        self.recover = Recover(self)
        self.renewal_agents = RenewalAgents(self)
        self.route_reports = RouteReports(self)
        self.routes = Routes(self)
        self.sales_meetings = SalesMeetings(self)
        self.search = Search(self)
        self.settings_certificates = SettingsCertificates(self)
        self.settings_classify = SettingsClassify(self)
        self.settings_data = SettingsData(self)
        self.settings_disclose = SettingsDisclose(self)
        self.settings_documents = SettingsDocuments(self)
        self.settings_general = SettingsGeneral(self)
        self.settings_marking = SettingsMarking(self)
        self.settings_notifications = SettingsNotifications(self)
        self.settings_security = SettingsSecurity(self)
        self.settings_uses = SettingsUses(self)
        self.settings_verify_pages = SettingsVerifyPages(self)
        self.setup = Setup(self)
        self.setup_steps = SetupSteps(self)
        self.shared_results = SharedResults(self)
        self.signatures = Signatures(self)
        self.signed_documents = SignedDocuments(self)
        self.signing_log = SigningLog(self)
        self.signups = Signups(self)
        self.sso = Sso(self)
        self.sso_sign_ins = SsoSignIns(self)
        self.support_tickets = SupportTickets(self)
        self.systems = Systems(self)
        self.test_runs = TestRuns(self)
        self.test_triggers = TestTriggers(self)
        self.timestamp_authority = TimestampAuthority(self)
        self.timestamps = Timestamps(self)
        self.trust_page = TrustPage(self)
        self.trust_pages = TrustPages(self)
        self.tsa_certificates = TsaCertificates(self)
        self.tsa_credentials = TsaCredentials(self)
        self.upgrade_requests = UpgradeRequests(self)
        self.uploads = Uploads(self)
        self.usage = Usage(self)
        self.verifications = Verifications(self)
        self.verify_page_feedback = VerifyPageFeedback(self)
        self.verify_pages = VerifyPages(self)
        self.watermark_keys = WatermarkKeys(self)
        self.webhook_deliveries = WebhookDeliveries(self)
        self.webhook_inbox = WebhookInbox(self)
        self.webhooks = Webhooks(self)
        self.workspace = Workspace(self)
        self.workspace_members = WorkspaceMembers(self)
