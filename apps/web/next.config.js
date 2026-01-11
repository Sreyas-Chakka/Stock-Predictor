/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  env: {
    ML_API_URL: process.env.NEXT_PUBLIC_ML_API_URL || 'http://localhost:8000',
  },
}

module.exports = nextConfig
