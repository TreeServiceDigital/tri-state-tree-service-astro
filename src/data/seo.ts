import raw from './seo.json';

export type SeoRecord = {
  ogType: string;
  twitterLabel1: string;
  twitterData1: string;
  twitterLabel2: string;
  twitterData2: string;
  articlePublished: string;
  articleModified: string;
  ogUpdated: string;
  schema: unknown;
};

export const seoByPath = raw as Record<string, SeoRecord>;
