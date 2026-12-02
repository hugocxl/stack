// The chrome every stack page shares, built from @hugocxl/components: the stack bar with the
// six libraries, a library's local nav, and the footer. The bar hydrates (scroll hairline,
// theme and sound switches); the footer is static.
import { useEffect, useState } from "react";
import { Footer, Masthead, Subnav, type SubnavLink } from "@hugocxl/components/react";
import { AudioLinesIcon } from "@hugocxl/icons/react/audio-lines";
import { BlocksIcon } from "@hugocxl/icons/react/blocks";
import { FingerprintIcon } from "@hugocxl/icons/react/fingerprint";
import { PenToolIcon } from "@hugocxl/icons/react/pen-tool";
import { ShapesIcon } from "@hugocxl/icons/react/shapes";
import { SwatchPaletteIcon } from "@hugocxl/icons/react/swatch-palette";
import { isSoundOn, setSoundOn, startSounds } from "./sounds";

export type ChromeProps = {
  /** The address prefix, such as "/stack". */
  base: string;
  section: "home" | "design-system" | "components" | "icons" | "vectors" | "sounds" | "brand";
  /** A library's own pages, under the stack bar. */
  subnav?: { name: string; href: string; current?: boolean; links: SubnavLink[] };
  /** One page link at the end of the bar. Defaults to GitHub. */
  pageLink?: { label: string; href: string };
};

export function StackBar({ base, section, subnav, pageLink }: ChromeProps) {
  const [sound, setSound] = useState(true);
  useEffect(() => {
    setSound(isSoundOn());
    return startSounds(`${base}/sounds/assets/`);
  }, [base]);
  const link = (path: string, label: string, icon: JSX.Element, id: ChromeProps["section"]) => ({ label, href: `${base}/${path}`, icon, current: section === id });
  return (
    <>
      <Masthead
        wordmark="@hugocxl"
        href={`${base}/`}
        links={[
          link("design-system/", "Design system", <SwatchPaletteIcon />, "design-system"),
          link("components/", "Components", <BlocksIcon />, "components"),
          link("icons/", "Icons", <ShapesIcon />, "icons"),
          link("vectors/", "Vectors", <PenToolIcon />, "vectors"),
          link("sounds/", "Sounds", <AudioLinesIcon />, "sounds"),
          link("brand/", "Brand", <FingerprintIcon />, "brand"),
        ]}
        pageLink={pageLink ?? { label: "GitHub", href: "https://github.com/hugocxl/stack" }}
        sound={{
          on: sound,
          onChange: (on) => {
            setSoundOn(on);
            setSound(on);
          },
        }}
      />
      {subnav && <Subnav name={subnav.name} href={subnav.href} current={subnav.current} links={subnav.links} />}
    </>
  );
}

export function StackFooter() {
  return (
    <Footer
      links={[{ label: `© ${new Date().getFullYear()} Hugo Corta` }]}
      secondary={[
        { label: "GitHub", href: "https://github.com/hugocxl" },
        { label: "npm", href: "https://www.npmjs.com/~hugocxl" },
      ]}
    />
  );
}
