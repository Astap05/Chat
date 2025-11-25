<script lang="ts">
  import Icon from "@iconify/svelte";
  import type { Color, Size } from "./types";

  interface Props {
    // Logic-related props
    onclick?: Function;
    onmousedown?: Function;
    onmouseup?: Function;
    onmouseenter?: Function;
    onmouseleave?: Function;
    caption?: string;
    icon?: string;
    disabled?: boolean;

    // Style-related props
    rounded?: boolean;
    filled?: boolean;
    color?: Color;
    size?: Size;
  };

  let {
    onclick,
    onmousedown,
    onmouseup,
    onmouseenter,
    onmouseleave,
    caption,
    icon,
    disabled,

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
    icon ? 'icon' : '',
  ]);

  function handleMouseEvent(event: MouseEvent, callback?: Function) {
    if (callback && !disabled) { callback(event) }
  }
</script>

<button
  class={selectors}
  onclick={(e) => handleMouseEvent(e, onclick)}
  onmousedown={(e) => handleMouseEvent(e, onmousedown)}
  onmouseup={(e) => handleMouseEvent(e, onmouseup)}
  onmouseenter={(e) => handleMouseEvent(e, onmouseenter)}
  onmouseleave={(e) => handleMouseEvent(e, onmouseleave)}
>
  {#if icon}
    <Icon width="60%" icon={icon} />
  {:else}
    {caption}
  {/if}
</button>

<style lang="scss" scoped>
  button {
    outline: unset;
    border: unset;
    cursor: pointer;
    text-wrap: nowrap;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;

    flex-shrink: 0;
    flex-grow: 0;

    border-radius: 4px;
    max-width: fit-content;
    box-shadow: 0 2px 2px 0 #00000022;

    transition: transform 220ms;

    &:hover {
      transform: translateY(-1px);
      transition: transform 50ms;
    }
    &:active {
      transform: translateY(0) scale(0.995);
    }

    &.rounded {
      border-radius: 9999px;
    }
    &.filled {
      width: 100%;
      max-width: 100%;
      flex-grow: 1;
    }
    &.disabled {
      cursor: not-allowed;
      opacity: 0.7;

      &:hover, &:active {
        transform: unset;
      }
    }

    &.icon {
      padding: unset;
      aspect-ratio: 1/1;
      display: flex;
      justify-content: center;
      align-items: center;
    }

    // size & color styles located at assets/style.scss
  }
</style>
