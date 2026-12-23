import type { NextConfig } from 'next';
import createNextIntlPlugin from 'next-intl/plugin';

const withNextIntl = createNextIntlPlugin('./i18n/request.ts');

const nextConfig: NextConfig = {
  allowedDevOrigins: [
    'olegsuvorov.com',
    'www.olegsuvorov.com',
    'api.olegsuvorov.com',
  ],
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'res.cloudinary.com',
        pathname: '/**',
      },
      {
        protocol: 'http',
        hostname: 'localhost',
        pathname: '/**',
      },
      {
        protocol: 'http',
        hostname: '127.0.0.1',
        pathname: '/**',
      },
      {
        protocol: 'http',
        hostname: 'api.olegsuvorov.com',
        pathname: '/**',
      },
      {
        protocol: 'https',
        hostname: 'api.olegsuvorov.com',
        pathname: '/**',
      },
      {
        protocol: 'https',
        hostname: 'olegsuvorov.com',
        pathname: '/**',
      },
    ],
  },
  async redirects() {
    return [
      {
        source: '/:locale(en|ru|lv)/privacy-policy',
        destination: '/:locale/privacy',
        permanent: true,
      },
      {
        source: '/:locale(en|ru|lv)/tools/heat-input',
        destination: '/:locale/tools',
        permanent: true,
      },
    ];
  },
};

export default withNextIntl(nextConfig);
