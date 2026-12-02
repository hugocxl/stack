import { Muted, Status, type BentoTileProps } from "@hugocxl/components/react";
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
export const meta = [<Status key="s">Free and open source</Status>, `${facts.count} vectors`, `${facts.categories} categories`, "MIT license"];
export const titles = {
  moments: <>Drawn for real moments. <Muted>Grouped by what you want to say.</Muted></>,
  states: <>Empty, failed, done. <Muted>Every state has a picture.</Muted></>,
  features: <>Your colors, any size. <Muted>Wherever you build.</Muted></>,
  coverage: <>One line weight. <Muted>Every kind of product.</Muted></>,
};
export const states: BentoTileProps[] = [
  { label: "Feedback and empty states", visual: <EmptyInboxVector />, title: "Empty inbox", href: url("vectors/browse.html#empty-inbox"), description: "For the first visit, before anything has arrived." },
  { label: "Commerce and fulfillment", visual: <PaymentFailedVector />, title: "Payment failed", href: url("vectors/browse.html#payment-failed"), description: "For the card that was declined, beside what to do next." },
  { label: "Service, booking and marketplaces", visual: <BookingConfirmedVector />, title: "Booking confirmed", href: url("vectors/browse.html#booking-confirmed"), description: "For the moment a reservation goes through." },
];
export const features: BentoTileProps[] = [
  { span: 3, icon: <ContrastIcon />, title: "Takes your colors", description: "Lines follow the color of the text around them, so they sit naturally in light and dark themes." },
  { span: 3, icon: <LayoutGridIcon />, title: "Any size", description: "Thin and sharp from a small card to a full-width hero." },
  { span: 3, icon: <CodeIcon />, title: "Every platform", description: "SVG, JavaScript, React and React Native, plus a Swift package for SwiftUI, UIKit and AppKit." },
  { span: 3, icon: <DownloadIcon />, title: "Free to use", description: "MIT licensed for personal and commercial work. Keep the license with copies of the source." },
];
const svg = (name: string) => read(`vectors/figures/${name}.svg`).trim().replace(/ color="[^"]*"/, "");
export const homeFigures = ["modular-design", "product-launch", "collaboration", "ai-assistant", "checkout", "empty-inbox"].map((name) => ({ name, title: catalog.find((item) => item.name === name)!.title, svg: svg(name) }));
export const browser = catalog.map(({ name, export: symbol, title, description, category, categoryId, placement }) => ({ name, export: symbol, title, description, category, categoryId, placement }));
