<script lang="ts">
  import Icon from "@iconify/svelte";
  import type { Color, Size } from "./types";

  interface Props {
    // Logic-related props
    oninput?: Function;
    onchange?: Function;
    onfocus?: Function;
    onblur?: Function;
    onkeydown?: Function;
    onkeyup?: Function;

    // Value and state props
    value?: string;
    placeholder?: string;
    disabled?: boolean;
    rows?: number;
    resize?: "none" | "both" | "horizontal" | "vertical";

    // Visual props
    icon?: string;

    // Style-related props
    rounded?: boolean;
    filled?: boolean;
    filledv?: boolean;
    color?: Color;
    size?: Size;
  };

  let {
    oninput,
    onchange,
    onfocus,
    onblur,
    onkeydown,
    onkeyup,

    value = $bindable(),
    placeholder,
    disabled,
    rows = 3,
    resize = "none",

    icon,

    rounded,
    filled,
    filledv,
    color = 'neutral',
    size = 'md',
  }: Props = $props();

  let selectors = $derived([
    `${color}-color`,
    `${size}-size`,
    disabled ? 'disabled' : '',
    rounded ? 'rounded' : '',
    filled ? 'filled' : '',
    filledv ? 'filledv' : '',
    icon ? 'has-icon' : '',
    `resize-${resize}`,
  ]);

  function handleEvent(event: Event, callback?: Function) {
    if (callback && !disabled) { callback(event) }
  }
</script>

<div class="textarea-container {selectors.join(' ')}">
  {#if icon}
    <div class="icon-wrapper">
      <Icon width="60%" icon={icon} class="textarea-icon" />
    </div>
  {/if}

  <textarea
    {placeholder}
    {disabled}
    {rows}

    oninput={(e) => handleEvent(e, oninput)}
    onchange={(e) => handleEvent(e, onchange)}
    onfocus={(e) => handleEvent(e, onfocus)}
    onblur={(e) => handleEvent(e, onblur)}
    onkeydown={(e) => handleEvent(e, onkeydown)}
    onkeyup={(e) => handleEvent(e, onkeyup)}
    bind:value
  ></textarea>
</div>

<style lang="scss" scoped>
  .textarea-container {
    display: flex;
    flex-wrap: nowrap;
    align-items: flex-start;
    gap: 0px;
    max-height: unset;
    height: unset;
    overflow: hidden;

    border-radius: 4px;
    box-shadow: 0 2px 2px 0 #00000022;

    transition: all 220ms;
    padding: 5px;

    &:hover {
      border-color: #9ca3af;
    }

    &:focus-within {
      border-color: #3b82f6;
      box-shadow: 0 0 0 3px #3b82f620;
    }

    &.rounded {
      border-radius: 8px;
    }

    &.filled {
      width: 100%;
    }
    &.filledv {
      height: 100%;
    }

    &.disabled {
      background-color: #f9fafb;
      border-color: #e5e7eb;
      opacity: 0.7;

      &:hover, &:focus-within {
        border-color: #e5e7eb;
        box-shadow: 0 1px 2px 0 #00000011;
      }
    }

    &.has-icon {
      padding-left: 0;
    }

    // Resize utilities
    &.resize-none {
      textarea {
        resize: none;
      }
    }
    &.resize-both {
      textarea {
        resize: both;
      }
    }
    &.resize-horizontal {
      textarea {
        resize: horizontal;
      }
    }
    &.resize-vertical {
      textarea {
        resize: vertical;
      }
    }

    .icon-wrapper {
      flex-shrink: 0;
      height: 100%;
      aspect-ratio: 1/1;
      display: flex;
      justify-content: center;
      align-items: flex-start;
      padding-top: 0.75rem;
    }

    textarea {
      flex: 1;
      outline: none;
      border: none;
      background: transparent;
      width: 100%;
      height: 100%;
      color: inherit;
      font-family: inherit;

      vertical-align: top;

      &:disabled {
        cursor: not-allowed;
      }

      &::placeholder {
        color: #9ca3af;
      }

      // Remove default textarea styling
      &::-webkit-resizer {
        border-width: 2px;
        border-color: transparent #9ca3af #9ca3af transparent;
      }
    }
  }
</style>
