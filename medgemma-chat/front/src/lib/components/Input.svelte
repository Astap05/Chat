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
    type?: "text" | "password" | "email" | "number";
    disabled?: boolean;

    // Visual props
    icon?: string;

    // Style-related props
    rounded?: boolean;
    filled?: boolean;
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

    value,
    placeholder,
    type = "text",
    disabled,

    icon,

    rounded,
    filled,
    color = 'neutral',
    size = 'md',
  }: Props = $props();

  let selectors = $derived([
    `${color}-color`,
    `${size}-size`,
    disabled ? 'disabled' : '',
    rounded ? 'rounded' : '',
    filled ? 'filled' : '',
    icon ? 'has-icon' : '',
  ]);

  function handleEvent(event: Event, callback?: Function) {
    if (callback && !disabled) { callback(event) }
  }
</script>

<div class="input-container {selectors.join(' ')}">
  {#if icon}
    <div class="icon-wrapper">
      <Icon width="60%" icon={icon} class="input-icon" />
    </div>
  {/if}

  <input
    {type}
    {placeholder}
    {disabled}

    class="input-field"
    oninput={(e) => handleEvent(e, oninput)}
    onchange={(e) => handleEvent(e, onchange)}
    onfocus={(e) => handleEvent(e, onfocus)}
    onblur={(e) => handleEvent(e, onblur)}
    onkeydown={(e) => handleEvent(e, onkeydown)}
    onkeyup={(e) => handleEvent(e, onkeyup)}
    bind:value
  />
</div>

<style lang="scss" scoped>
  .input-container {
    display: flex;
    flex-wrap: nowrap;
    align-items: center;
    gap: 0px;

    border-radius: 4px;
    box-shadow: 0 1px 2px 0 #00000011;

    transition: all 220ms;

    &:hover {
      border-color: #9ca3af;
    }

    &:focus-within {
      border-color: #3b82f6;
      box-shadow: 0 0 0 3px #3b82f620;
    }

    &.rounded {
      border-radius: 9999px;
    }

    &.filled {
      width: 100%;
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

    .icon-wrapper { // hack
      flex-shrink: 0;
      height: 100%;
      aspect-ratio: 1/1;
      display: flex;
      justify-content: center;
      align-items: center;
    }

    .input-field {
      flex: 1;
      outline: none;
      border: none;
      background: transparent;
      width: 100%;
      color: inherit;

      &:disabled {
        cursor: not-allowed;
      }

      &::placeholder {
        color: #9ca3af;
      }
    }
  }
</style>
