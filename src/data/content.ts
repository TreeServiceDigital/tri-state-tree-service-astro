import raw from './content.json';

export type ContentImage = {
  src: string;
  width: number;
  height: number;
  alt?: string;
};

export type ArchivePost = {
  href: string;
  title: string;
  date: string;
  category: string;
  excerpt: string;
  image: ContentImage | null;
};

export type ContentPage = {
  path: string;
  template: string;
  title: string;
  description: string;
  h1: string;
  html?: string;
  content?: string;
  bio?: string;
  date?: string;
  category?: string;
  categoryHref?: string;
  image?: ContentImage | null;
  photos?: ContentImage[];
  posts?: ArchivePost[];
  pagination?: { older: string; newer: string };
  florida?: { name: string; href: string }[];
  alabama?: { name: string; href: string }[];
  intro?: string;
  googleUrl?: string;
  facebookUrl?: string;
  nicejobId?: string;
  formId?: string;
  banner?: ContentImage;
};

export const contentPages = raw.pages as ContentPage[];
export const contentByPath = Object.fromEntries(contentPages.map((page) => [page.path, page]));
export const pageBanner = (contentPages.find((page) => page.banner)?.banner ?? {
  src: '/images/banner.webp',
  width: 1600,
  height: 666,
}) as ContentImage;
