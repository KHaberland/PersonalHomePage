import type { NextConfig } from 'next';
import createNextIntlPlugin from 'next-intl/plugin';

const withNextIntl = createNextIntlPlugin('./i18n/request.ts');

function djangoOrigin(): string {
  const explicit = process.env.DJANGO_INTERNAL_URL?.trim();
  if (explicit) {
    return explicit.replace(/\/$/, '');
  }

  const apiUrl =
    process.env.NEXT_PUBLIC_API_URL?.trim() || 'http://localhost:8000/api';
  return apiUrl.replace(/\/api\/?$/, '');
}

const nextConfig: NextConfig = {
  skipTrailingSlashRedirect: true,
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
  async rewrites() {
    const backend = djangoOrigin();
    return [
      { source: '/manage', destination: `${backend}/manage/` },
      { source: '/manage/', destination: `${backend}/manage/` },
      {
        source: '/manage/:path+/',
        destination: `${backend}/manage/:path+/`,
      },
      { source: '/manage/:path+', destination: `${backend}/manage/:path+/` },
      { source: '/static/:path*', destination: `${backend}/static/:path*` },
      {
        source: '/ckeditor5/:path+/',
        destination: `${backend}/ckeditor5/:path+/`,
      },
      {
        source: '/ckeditor5/:path+',
        destination: `${backend}/ckeditor5/:path+/`,
      },
      { source: '/media/:path*', destination: `${backend}/media/:path*` },
    ];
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
