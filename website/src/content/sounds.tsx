import type { BentoTileProps, LinkListItem } from "@hugocxl/components/react";
import { ArrowDownUpIcon } from "@hugocxl/icons/react/arrow-down-up";
import { AudioLinesIcon } from "@hugocxl/icons/react/audio-lines";
import { CodeIcon } from "@hugocxl/icons/react/code";
import { HandIcon } from "@hugocxl/icons/react/hand";
import { feedback, groups, soundNames, sounds, type SoundName } from "@hugocxl/sounds";
import { url, versions } from "../lib/site";

export const facts = { count: String(soundNames.length), haptics: String(Object.keys(feedback).length), version: versions.sounds };
export const leads = {
  try: (
    <>
      Each press picks a different recording of the same switch, <strong>so the tenth click sounds as real as the first</strong>.
    </>
  ),
  groups: (
    <>
      Every recording is a press and a release, <strong>grouped by the thing that made it</strong>. Open a group to hear each one.
    </>
  ),
  features: (
    <>
      Real switches, recorded close and trimmed tight, <strong>with the same names on every platform</strong>.
    </>
  ),
  install: (
    <>
      Play press on pointerdown and release on pointerup, or <strong>wire both with one call</strong>. The docs show every call; all audio is from Button Sounds by Josh W. Comeau.
    </>
  ),
};
export const credit = (
  <>
    Recordings by <a href="https://buttons.joshwcomeau.com/">Josh W. Comeau</a>
  </>
);
export const pads: { name: SoundName; kind: string }[] = [
  { name: "hi75-soft", kind: "Keyboard" },
  { name: "ps5-snappy", kind: "Button" },
  { name: "guitar-toggle-on", kind: "Toggle" },
  { name: "camera-latch", kind: "Latch" },
  { name: "hi75-knob", kind: "Knob" },
  { name: "lock-closed", kind: "Lock" },
];
export const features: BentoTileProps[] = [
  { span: 3, icon: <AudioLinesIcon />, label: "Samples", title: "Multi-sampled.", description: "Each sprite carries 4 to 8 recordings of the same physical switch, picked at random on every play." },
  { span: 3, icon: <ArrowDownUpIcon />, label: "Pairs", title: "Press and release.", description: "Play press on pointerdown and release on pointerup, or wire both with wireUp." },
  { span: 3, icon: <HandIcon />, label: "Haptics", title: "Haptics included.", description: `${facts.haptics} iOS-style haptics map to recordings and vibrate on devices that can.` },
  { span: 3, icon: <CodeIcon />, label: "Platforms", title: "Zero dependencies.", description: "Plain JavaScript, React or Swift, with the same names on every platform." },
];
let number = 0;
export const sections = Object.entries(groups).map(([group, heading]) => {
  const list = soundNames.filter((name) => sounds[name].group === group).map((name) => ({ name, ...sounds[name] }));
  const start = number + 1;
  number += list.length;
  return { group, heading, start, sounds: list.map(({ name, title, description, samples }) => ({ name, title, description, samples })) };
});
export const haptics = Object.entries(feedback).map(([kind, { sound }]) => ({ kind: kind as keyof typeof feedback, sound: String(sound) }));
import { TactileFeedbackVector } from "@hugocxl/vectors/react/tactile-feedback";
export const tactile = <TactileFeedbackVector />;

export const groupRows: LinkListItem[] = sections.map((section, index) => ({
  label: `2.${index + 1}`,
  title: section.heading,
  description: section.sounds.slice(0, 3).map((sound) => sound.name).join(", ") + (section.sounds.length > 3 ? "…" : ""),
  tag: `${section.sounds.length} sounds`,
  href: url(`sounds/listen.html#${section.group}`),
}));
