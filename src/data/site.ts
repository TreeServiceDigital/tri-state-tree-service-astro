export const site = {
  name: 'Tri-State Tree Service',
  phoneDisplay: '850-876-8003',
  phoneHref: 'tel:+18508768003',
  email: 'sales@tristatetree.com',
  addressLine1: '6146 Mobile Hwy',
  addressLine2: 'Pensacola, FL 32526',
  hours: 'Open 24/7',
  financingUrl: 'https://www.enhancify.com/tri-state-tree-service-financing-offers',
  creditName: 'Tree Service Digital',
  creditUrl: 'https://treeservicedigital.com/',
  estimateFormUrl: 'https://api.leadconnectorhq.com/widget/form/agjcPeqSL1WIeNmIA12o',
  mapEmbedUrl:
    'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3438.9797598120126!2d-87.30477268487495!3d30.465011381731234!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x8890bec5a5ebbf99%3A0x2af195d2a8e5acfc!2sTri-State%20Tree%20Service!5e0!3m2!1sen!2sus!4v1663952172261!5m2!1sen!2sus',
  coiUrl: '/docs/certificate-of-insurance.pdf',
};

export const navItems = [
  {
    label: 'Meet Tri-State Tree Service',
    href: '#',
    children: [
      { label: 'About Us', href: '/about-us/' },
      { label: 'Why Choose Us', href: '/why-choose-us/' },
      { label: 'Reviews', href: '/reviews/' },
      { label: 'Accreditations', href: '/accreditations/' },
      { label: 'Privacy and Security', href: '/privacy-and-security/' },
      { label: 'Financing', href: site.financingUrl, external: true },
    ],
  },
  {
    label: 'Services',
    href: '/services/',
    children: [
      { label: 'Tree Removal', href: '/services/tree-removal/' },
      { label: 'Tree Trimming & Pruning', href: '/services/tree-trimming-pruning/' },
      { label: 'Emergency Services', href: '/services/emergency-services-storm-cleanup/' },
      { label: 'Commercial Services', href: '/services/commercial-tree-services/' },
      { label: 'Land Clearing', href: '/services/land-clearing/' },
      { label: 'Excavation', href: '/services/excavation/' },
      { label: 'Plant Healthcare', href: '/services/plant-healthcare/' },
      { label: 'Tree Healthcare', href: '/services/tree-healthcare/' },
      { label: 'Stump Grinding', href: '/services/stump-grinding-root-removal/' },
      { label: 'Permit Assistance', href: '/services/permit-assistance/' },
    ],
  },
  { label: 'Service Areas', href: '/service-areas/' },
  {
    label: 'Resources',
    href: '#',
    children: [
      { label: 'Blog', href: '/blog/' },
      { label: 'FAQ', href: '/faq/' },
    ],
  },
  { label: 'Contact Us', href: '/contact-us/' },
];

export const footerLinks = [
  { label: 'Home', href: '/' },
  { label: 'About Us', href: '/about-us/' },
  { label: 'Reviews', href: '/reviews/' },
  { label: 'FAQ', href: '/faq/' },
  { label: 'Privacy and Security', href: '/privacy-and-security/' },
  { label: 'Privacy Policy', href: '/privacy-policy/' },
  { label: 'Contact Us', href: '/contact-us/' },
];
