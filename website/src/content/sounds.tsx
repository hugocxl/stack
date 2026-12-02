import { Muted, Status, type BentoTileProps } from "@hugocxl/components/react";
import { ArrowDownUpIcon } from "@hugocxl/icons/react/arrow-down-up";
import { AudioLinesIcon } from "@hugocxl/icons/react/audio-lines";
import { CodeIcon } from "@hugocxl/icons/react/code";
import { HandIcon } from "@hugocxl/icons/react/hand";
import { feedback, groups, soundNames, sounds, type SoundName } from "@hugocxl/sounds";
import { versions } from "../lib/site";

export const facts = { count: String(soundNames.length), haptics: String(Object.keys(feedback).length), version: versions.sounds };
export const meta = [<Status key="v">Version {facts.version}</Status>, `${facts.count} sounds`, `${facts.haptics} haptics`, "MIT license"];
export const titles = {
  try: <>Press one. <Muted>Then press it again.</Muted></>,
  features: <>Recorded, not synthesized. <Muted>Tuned for interfaces.</Muted></>,
};
export const pads: { name: SoundName; kind: string }[] = [
  { name: "hi75-soft", kind: "Keyboard" },
  { name: "ps5-snappy", kind: "Button" },
  { name: "guitar-toggle-on", kind: "Toggle" },
  { name: "camera-latch", kind: "Latch" },
  { name: "hi75-knob", kind: "Knob" },
  { name: "lock-closed", kind: "Lock" },
];
export const features: BentoTileProps[] = [
  { span: 3, icon: <AudioLinesIcon />, title: "Multi-sampled", description: "Each sprite carries 4 to 8 recordings of the same physical switch, picked at random on every play." },
  { span: 3, icon: <ArrowDownUpIcon />, title: "Press and release", description: "Play press on pointerdown and release on pointerup, or wire both with wireUp." },
  { span: 3, icon: <HandIcon />, title: "Haptics included", description: `${facts.haptics} iOS-style haptics map to recordings and vibrate on devices that can.` },
  { span: 3, icon: <CodeIcon />, title: "Zero dependencies", description: "Plain JavaScript, React or Swift, with the same names on every platform." },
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
