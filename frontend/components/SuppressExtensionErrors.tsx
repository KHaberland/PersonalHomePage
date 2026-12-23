import Script from 'next/script';

/**
 * Phantom / MetaMask and similar wallets throw
 * "Cannot redefine property: ethereum" when they inject
 * into the page. Next.js Dev Overlay treats that as an
 * app runtime error. Filter extension noise early, before
 * Next registers its own window error listeners.
 */
const SUPPRESS_EXTENSION_ERRORS = `
(function () {
  function isExtensionNoise(event) {
    var msg = (event && event.message) || '';
    var filename = (event && event.filename) || '';
    var error = event && event.error;
    var stack = (error && error.stack) || '';
    if (filename.indexOf('chrome-extension://') === 0) return true;
    if (filename.indexOf('moz-extension://') === 0) return true;
    if (stack.indexOf('chrome-extension://') !== -1) return true;
    if (stack.indexOf('moz-extension://') !== -1) return true;
    if (msg.indexOf('Cannot redefine property: ethereum') !== -1) return true;
    return false;
  }

  window.addEventListener(
    'error',
    function (event) {
      if (isExtensionNoise(event)) {
        event.preventDefault();
        event.stopImmediatePropagation();
      }
    },
    true
  );

  window.addEventListener(
    'unhandledrejection',
    function (event) {
      var reason = event && event.reason;
      var msg = (reason && reason.message) || String(reason || '');
      var stack = (reason && reason.stack) || '';
      if (
        msg.indexOf('Cannot redefine property: ethereum') !== -1 ||
        stack.indexOf('chrome-extension://') !== -1 ||
        stack.indexOf('moz-extension://') !== -1
      ) {
        event.preventDefault();
        event.stopImmediatePropagation();
      }
    },
    true
  );
})();
`;

export function SuppressExtensionErrors() {
  return (
    <Script
      id="suppress-extension-errors"
      strategy="beforeInteractive"
      dangerouslySetInnerHTML={{ __html: SUPPRESS_EXTENSION_ERRORS }}
    />
  );
}
