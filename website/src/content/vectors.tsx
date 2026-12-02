import type { BentoTileProps } from "@hugocxl/components/react";
import { CodeIcon } from "@hugocxl/icons/react/code";
import { ContrastIcon } from "@hugocxl/icons/react/contrast";
import { DownloadIcon } from "@hugocxl/icons/react/download";
import { LayoutGridIcon } from "@hugocxl/icons/react/layout-grid";
import { BookingConfirmedVector } from "@hugocxl/vectors/react/booking-confirmed";
import { EmptyInboxVector } from "@hugocxl/vectors/react/empty-inbox";
import { PaymentFailedVector } from "@hugocxl/vectors/react/payment-failed";
import { format, read, url, vectorCatalog } from "../lib/site";

type Item = { name: string; export: string; title: string; description: string; category: string; categoryId: string; placement: string };
const catalog = vectorCatalog as unknown as Item[];
export const categories = [...new Map(catalog.map((item) => [item.categoryId, item.category])).entries()].sort((a, b) => a[1].localeCompare(b[1])).map(([id, title]) => ({ id, title }));
export const facts = { count: format(catalog.length), categories: String(categories.length) };
export const leads = {
  moments: (
    <>
      Every vector has a place on a site in mind: <strong>a launch page, a failed payment, a booking that went through</strong>.
    </>
  ),
  states: (
    <>
      The screens people reach when something is missing, wrong or finished <strong>deserve a picture too</strong>, beside what to do next.
    </>
  ),
  features: (
    <>
      Lines follow the color of the text around them, so <strong>they sit in Night and Paper alike</strong>, from a small card to a full-width hero.
    </>
  ),
  coverage: (
    <>
      One line weight and one 4:3 frame across {facts.categories} categories, <strong>imported one drawing at a time</strong>.
    </>
  ),
};
export const credit = (
  <>
    Built by <a href="https://github.com/hugocxl">@hugocxl</a>
  </>
);
export const states: BentoTileProps[] = [
  { label: "Feedback and empty states", visual: <EmptyInboxVector />, title: "Empty inbox", href: url("vectors/browse.html#empty-inbox"), description: "For the first visit, before anything has arrived." },
  { label: "Commerce and fulfillment", visual: <PaymentFailedVector />, title: "Payment failed", href: url("vectors/browse.html#payment-failed"), description: "For the card that was declined, beside what to do next." },
  { label: "Service, booking and marketplaces", visual: <BookingConfirmedVector />, title: "Booking confirmed", href: url("vectors/browse.html#booking-confirmed"), description: "For the moment a reservation goes through." },
];
export const features: BentoTileProps[] = [
  { span: 3, icon: <ContrastIcon />, label: "Color", title: "Takes your colors.", description: "Lines follow the color of the text around them, so they sit in Night and Paper alike." },
  { span: 3, icon: <LayoutGridIcon />, label: "Size", title: "Any size.", description: "Thin and sharp from a small card to a full-width hero." },
  { span: 3, icon: <CodeIcon />, label: "Platforms", title: "Every platform.", description: "SVG, JavaScript, React and React Native, plus a Swift package for SwiftUI, UIKit and AppKit." },
  { span: 3, icon: <DownloadIcon />, label: "License", meta: "MIT", metaTone: "ink", title: "Free to use.", description: "MIT licensed for personal and commercial work. Keep the license with copies of the source." },
];
const svg = (name: string) => read(`vectors/figures/${name}.svg`).trim().replace(/ color="[^"]*"/, "");
export const homeFigures = ["modular-design", "product-launch", "collaboration", "ai-assistant", "checkout", "empty-inbox"].map((name) => ({ name, title: catalog.find((item) => item.name === name)!.title, svg: svg(name) }));
export const browser = catalog.map(({ name, export: symbol, title, description, category, categoryId, placement }) => ({ name, export: symbol, title, description, category, categoryId, placement }));
