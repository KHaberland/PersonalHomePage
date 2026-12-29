import type { CookieConsentLabels } from './types';

/** EN fallbacks when CMS / messages labels are missing. */
export const DEFAULT_COOKIE_CONSENT_LABELS: CookieConsentLabels = {
  bannerText:
    'Only necessary cookies are used. Analytics and marketing are currently off.',
  acceptAll: 'Accept all',
  rejectAll: 'Reject all',
  managePreferences: 'Manage preferences',
  cookiePolicyLink: 'Read our Cookie Policy.',
  necessaryTitle: 'Necessary cookies',
  necessaryDesc:
    'Required for the site to work: session, security and language preferences.',
  necessaryAlwaysActive: 'Always active',
  analyticsTitle: 'Analytics cookies',
  analyticsDesc:
    'Analytics is currently not enabled on this site. This category stays off unless a provider is added later.',
  marketingTitle: 'Marketing cookies',
  marketingDesc:
    'Used for email tracking pixels and advertising if enabled later. Currently not in use.',
  savePreferences: 'Save preferences',
  modalTitle: 'Cookie preferences',
  closeLabel: 'Close',
  cookieSettings: 'Cookie settings',
};
