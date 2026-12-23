"""API description of this add-on, read by ta_core."""
ADDON = "TA-dolibarr_audit_for_splunk"
ROOT = "ta_dolibarr_audit_for_splunk"
STREAMS = {'dolibarr_audit_events': {'sourcetype': 'dolibarr:event',
                           'spec': {'handler': 'dolibarr',
                                    'url': '{url}/api/index.php/agendaevents',
                                    'headers': {'DOLAPIKEY': '{api_token}'},
                                    'time': 'datec'}}}
