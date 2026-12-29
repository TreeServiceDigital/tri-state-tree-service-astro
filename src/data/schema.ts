import { faqPageFaqs, homepageFaqs, type FaqItem } from './faqs';

const faqEntities = (items: FaqItem[]) =>
  items.map((item) => ({
    '@type': 'Question',
    name: item.q,
    acceptedAnswer: {
      '@type': 'Answer',
      text: item.a,
    },
  }));

export const localBusinessSchema = {
  '@context': 'https://schema.org',
  '@type': ['HomeAndConstructionBusiness', 'LocalBusiness'],
  '@id': 'https://tristatetree.com/#organization',
  name: 'Tri-State Tree Service',
  url: 'https://tristatetree.com',
  description:
    "Tri-State Tree Service is a locally owned, family business serving Pensacola and the Gulf Coast. Our ISA-certified arborists are licensed and insured, and we are open 24/7 for the tree that can't wait. We look at the tree, explain your options, and give you a free estimate. Then we handle the removal and the cleanup. Services include tree removal, crane-assisted removal for hard-to-reach trees, tree trimming, stump grinding, storm cleanup and emergency tree service.",
  telephone: '+1-850-876-8003',
  email: 'sales@tristatetree.com',
  image: 'https://tristatetree.com/wp-content/uploads/tri-state-logo-square.jpg',
  logo: 'https://tristatetree.com/wp-content/uploads/tri-state-logo-square.jpg',
  address: {
    '@type': 'PostalAddress',
    streetAddress: '6146 Mobile Hwy',
    addressLocality: 'Pensacola',
    addressRegion: 'FL',
    postalCode: '32526',
    addressCountry: 'US',
  },
  geo: {
    '@type': 'GeoCoordinates',
    latitude: 30.4650114,
    longitude: -87.302584,
  },
  hasMap: 'https://www.google.com/maps?cid=3094419150989536508',
  openingHoursSpecification: [
    {
      '@type': 'OpeningHoursSpecification',
      dayOfWeek: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
      opens: '00:00',
      closes: '23:59',
    },
  ],
  areaServed: [
    { '@type': 'City', name: 'Pensacola, FL' },
    { '@type': 'City', name: 'Pensacola Beach, FL' },
    { '@type': 'City', name: 'West Pensacola, FL' },
    { '@type': 'AdministrativeArea', name: 'Escambia County, FL' },
    { '@type': 'AdministrativeArea', name: 'Santa Rosa County, FL' },
    { '@type': 'AdministrativeArea', name: 'Okaloosa County, FL' },
    { '@type': 'AdministrativeArea', name: 'Mobile County, AL' },
    { '@type': 'AdministrativeArea', name: 'Baldwin County, AL' },
  ],
  hasOfferCatalog: {
    '@type': 'OfferCatalog',
    name: 'Tree services',
    itemListElement: [
      {
        '@type': 'Offer',
        itemOffered: {
          '@type': 'Service',
          name: 'Tree Removal',
          url: 'https://tristatetree.com/services/tree-removal/',
        },
      },
      {
        '@type': 'Offer',
        itemOffered: {
          '@type': 'Service',
          name: 'Tree Trimming & Pruning',
          url: 'https://tristatetree.com/services/tree-trimming-pruning/',
        },
      },
      {
        '@type': 'Offer',
        itemOffered: {
          '@type': 'Service',
          name: 'Stump Grinding & Root Removal',
          url: 'https://tristatetree.com/services/stump-grinding-root-removal/',
        },
      },
      {
        '@type': 'Offer',
        itemOffered: {
          '@type': 'Service',
          name: 'Emergency Services & Storm Cleanup',
          url: 'https://tristatetree.com/services/emergency-services-storm-cleanup/',
        },
      },
      {
        '@type': 'Offer',
        itemOffered: {
          '@type': 'Service',
          name: 'Land Clearing',
          url: 'https://tristatetree.com/services/land-clearing/',
        },
      },
      {
        '@type': 'Offer',
        itemOffered: {
          '@type': 'Service',
          name: 'Commercial Tree Services',
          url: 'https://tristatetree.com/services/commercial-tree-services/',
        },
      },
    ],
  },
  sameAs: [
    'https://www.google.com/maps?cid=3094419150989536508',
    'https://www.facebook.com/besttreeservicegulfcoast/',
  ],
};

export const homepageFaqSchema = {
  '@context': 'https://schema.org',
  '@type': 'FAQPage',
  '@id': 'https://tristatetree.com/#faq',
  isPartOf: {
    '@id': 'https://tristatetree.com/#webpage',
  },
  mainEntity: faqEntities(homepageFaqs),
};

export const faqPageSchema = {
  '@context': 'https://schema.org',
  '@type': 'FAQPage',
  mainEntity: faqEntities(faqPageFaqs),
};

export function extraSchemasForPath(path: string) {
  const schemas: unknown[] = [localBusinessSchema];
  if (path === '/') schemas.push(homepageFaqSchema);
  if (path === '/faq/') schemas.push(faqPageSchema);
  return schemas;
}
