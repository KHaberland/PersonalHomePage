import { Inter } from 'next/font/google';
import type { Metadata } from 'next';
import { headers } from 'next/headers';
import './globals.css';
import { SuppressExtensionErrors } from '@/components/SuppressExtensionErrors';
import { getBaseUrl, SITE_NAME } from '@/lib/seo';

const inter = Inter({
  subsets: ['latin', 'cyrillic'],
  display: 'swap',
  variable: '--font-inter',
});

export const metadata: Metadata = {
  metadataBase: new URL(getBaseUrl()),
  title: {
    default: SITE_NAME,
    template: `%s | ${SITE_NAME}`,
  },
  description:
    'Engineering Decision System for welding: solution patterns, real-world validation, structured knowledge, and calculation tools for MIG/MAG, TIG, shielding gases, and defects.',
  openGraph: {
    type: 'website',
    locale: 'en_US',
  },
  twitter: {
    card: 'summary_large_image',
  },
  icons: {
    icon: '/icon.svg',
  },
};

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  const localeHeader = (await headers()).get('x-next-locale');
  const lang =
    localeHeader === 'ru' || localeHeader === 'lv' || localeHeader === 'en'
      ? localeHeader
      : 'en';

  return (
    <html lang={lang} className={inter.variable}>
      <body
        className={`${inter.className} antialiased bg-background text-foreground min-h-screen`}
      >
        <SuppressExtensionErrors />
        {children}
      </body>
    </html>
  );
}
