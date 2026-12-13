import { defineConfig } from 'vitepress'

// Adapt titles, paths, and base to the target repo and actual hosting URL.
// Include only links to pages that exist.
export default defineConfig({
  title: 'Project docs',
  description: 'Project documentation',
  base: '/',
  themeConfig: {
    nav: [
      { text: 'Home', link: '/' },
      { text: 'Guide', link: '/guide/getting-started' },
    ],
    sidebar: [
      {
        text: 'Guide',
        items: [
          { text: 'Getting started', link: '/guide/getting-started' },
        ],
      },
    ],
    search: { provider: 'local' },
  },
})
