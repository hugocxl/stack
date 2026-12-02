# @hugocxl/components

### The design system, as components.

Buttons, fields, feedback, content and the page itself, built on
[@hugocxl/design-system](https://hugocxl.github.io/stack/design-system/) tokens. Every
component starts as a platform-neutral recipe, and React and SwiftUI build the same one.

The look is Night: a near-black canvas (Paper is its exact inverse), square corners, 1px
hairlines and one weight. Hedvig Letters Serif speaks (titles, leads, big numbers), Hedvig
Letters Sans explains (body and controls) and JetBrains Mono labels (code, indices, readouts).
The interface is monochrome; one yellow signal marks what is live.

[See every component](https://hugocxl.github.io/stack/components/)

## React

```sh
pnpm add @hugocxl/components
```

```tsx
import "@hugocxl/components/styles.css"; // the fonts, the tokens and the components
import { Button, Command, Status } from "@hugocxl/components/react";

<Button arrow>Get started</Button>
<Command command="pnpm add @hugocxl/components" />
<Status tone="ink">On device</Status>
```

## Swift

Add `https://github.com/hugocxl/stack` with Swift Package Manager and use the `Components`
library:

```swift
import Components

DSPage {
    DSTitle("Settings", byline: "Fieldwork")
    DSSwitch("Sounds", isOn: $sounds)
    DSButton("Save changes") { save() }
}
```

## Recipes

`@hugocxl/components/recipes.json` lists every recipe: what it is for, its anatomy, options,
states, tokens, rules and accessibility.

## License

[MIT](LICENSE). Made by [Hugo](https://github.com/hugocxl).
