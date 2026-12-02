// The sounds site's players. A press on a player always plays, even with the bar's sound
// switch off: here the sound is the content, not feedback.
import { useEffect, useRef } from "react";
import { Button, Columns, Inline, List, TextField } from "@hugocxl/components/react";
import { DownloadIcon } from "@hugocxl/icons/react/download";
import { PlayTriangleIcon } from "@hugocxl/icons/react/play-triangle";
import { haptic, press, release, setBaseUrl, setEnabled, type Feedback, type SoundName } from "@hugocxl/sounds";
import { isSoundOn } from "../../chrome/sounds";

function useAssets(base: string) {
  useEffect(() => setBaseUrl(`${base}/sounds/assets/`), [base]);
}
const always = (action: () => void) => {
  setEnabled(true);
  action();
  setEnabled(isSoundOn());
};
const pressHandlers = (name: SoundName) => ({
  onPointerDown: (event: React.PointerEvent) => {
    if (event.button !== 0) return;
    always(() => press(name));
    addEventListener("pointerup", () => always(() => release(name)), { once: true });
  },
  onKeyDown: (event: React.KeyboardEvent) => {
    if ((event.key === " " || event.key === "Enter") && !event.repeat) always(() => press(name));
  },
  onKeyUp: (event: React.KeyboardEvent) => {
    if (event.key === " " || event.key === "Enter") always(() => release(name));
  },
});

export function SoundPads({ base, pads }: { base: string; pads: { name: SoundName; kind: string }[] }) {
  useAssets(base);
  return (
    <div data-site-player="">
      <Columns min="7rem" gap={2}>
        {pads.map((pad) => (
          <Button key={pad.name} variant="outline" size="xl" data-sound="none" {...pressHandlers(pad.name)}>
            {pad.kind}
          </Button>
        ))}
      </Columns>
    </div>
  );
}

export function SoundList({ base, sounds, start = 1 }: { base: string; sounds: { name: SoundName; title: string; description: string; samples: number }[]; start?: number }) {
  useAssets(base);
  return (
    <div data-site-player="">
      <List
        items={sounds.map((sound, index) => ({
          key: sound.name,
          label: String(start + index).padStart(2, "0"),
          title: (
            <Button variant="plain" icon={<PlayTriangleIcon />} data-sound="none" {...pressHandlers(sound.name)}>
              {sound.name}
            </Button>
          ),
          description: `${sound.description} ${sound.title} · ${sound.samples} press/release pairs`,
          trailing: (
            <Button variant="ghost" size="sm" icon={<DownloadIcon />} href={`${base}/sounds/assets/${sound.name}.mp3`} download={`${sound.name}.mp3`} aria-label={`Download ${sound.name} as MP3`}>
              MP3
            </Button>
          ),
        }))}
      />
    </div>
  );
}

export function Haptics({ base, kinds }: { base: string; kinds: { kind: Feedback; sound: string }[] }) {
  useAssets(base);
  return (
    <div data-site-player="">
      <Inline gap={2}>
        {kinds.map(({ kind, sound }) => (
          <Button key={kind} variant="secondary" size="sm" aria-label={`${kind}, plays ${sound}`} data-sound="none" onClick={() => always(() => haptic(kind))}>
            {kind}
          </Button>
        ))}
      </Inline>
    </div>
  );
}

export function TypingField({ base }: { base: string }) {
  useAssets(base);
  const ref = useRef<HTMLInputElement>(null);
  return (
    <div data-site-player="">
      <TextField
        ref={ref as never}
        label="Type to hear the keys"
        placeholder="Type to hear the keys"
        autoComplete="off"
        spellCheck={false}
        onKeyDown={(event) => {
          if (event.metaKey || event.ctrlKey || event.altKey || event.nativeEvent.isComposing) return;
          if (event.repeat) return always(() => press("hi75-knob"));
          if (event.key === " ") always(() => press("hi75-space"));
          else if (["Enter", "Backspace", "Delete", "Tab"].includes(event.key)) always(() => press("halo-shift"));
          else if (event.key.length === 1) always(() => press("hi75-soft"));
        }}
        onKeyUp={(event) => {
          if (event.metaKey || event.ctrlKey || event.altKey) return;
          if (event.key === " ") always(() => release("hi75-space"));
          else if (["Enter", "Backspace", "Delete", "Tab"].includes(event.key)) always(() => release("halo-shift"));
          else if (event.key.length === 1) always(() => release("hi75-soft"));
        }}
      />
    </div>
  );
}
