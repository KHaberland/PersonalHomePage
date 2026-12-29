import createMiddleware from 'next-intl/middleware';
import { NextRequest } from 'next/server';
import { routing } from './i18n/routing';

const intlMiddleware = createMiddleware(routing);

function localeFromPath(pathname: string): string {
  const segment = pathname.split('/')[1];
  if (segment === 'en' || segment === 'ru' || segment === 'lv') {
    return segment;
  }
  return routing.defaultLocale;
}

export function proxy(request: NextRequest) {
  const locale = localeFromPath(request.nextUrl.pathname);
  const requestHeaders = new Headers(request.headers);
  requestHeaders.set('x-next-locale', locale);
  const localizedRequest = new NextRequest(request, {
    headers: requestHeaders,
  });
  return intlMiddleware(localizedRequest);
}

export const config = {
  matcher: [
    '/((?!api|trpc|_next|_vercel|manage|admin|ckeditor5|media|static|.*\\..*).*)',
  ],
};
