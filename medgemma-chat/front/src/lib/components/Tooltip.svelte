<script lang="ts">
  import { onDestroy } from "svelte";
  import type { Color, Size } from "./types";

  interface Props {
    // Logic-related props
    caption?: string;
    delay?: number; // delay in millis before tooltip showup

    // Style-related props
    color?: Color;
    size?: Size;
    filled?: boolean;
    children: Function;
    disabled?: boolean;
    position?: "top" | "bottom";
  };

  let {
    caption,
    delay = 100,

    color = 'neutral',
    size = 'md',
    filled,
    children,
    disabled = false,
    position = "bottom",
  }: Props = $props();

  let visible = $state(false);
  let timeoutId: ReturnType<typeof setTimeout>;
  let selectors = $derived([
    `${color}-color`,
    `${size}-size`,
    position,
    'tooltip',
    visible ? 'visible' : '',
  ]);

  function showTooltip() {
    timeoutId = setTimeout(() => {
      visible = true;
    }, delay);
  }

  function hideTooltip() {
    clearTimeout(timeoutId);
    visible = false;
  }

  onDestroy(() => {
    clearTimeout(timeoutId);
  });
</script>

<div
  class={['tooltip-container', filled ? 'filled' : '']}
  role="tooltip"
  onmouseenter={showTooltip}
  onmouseleave={hideTooltip}
  onfocus={showTooltip}
  onblur={hideTooltip}
>
  {@render children?.()}
  {#if visible && !disabled}
    <div role="tooltip" class={selectors}>
      {caption}
    </div>
  {/if}
</div>

<style lang="scss" scoped>
  .tooltip-container {
    position: relative;
    display: flex;

    &.filled {
      width: 100%;
      flex-shrink: 1;
    }
  }

  .tooltip {
    position: absolute;
    z-index: 1000;
    padding: 8px 12px;
    border-radius: 6px;
    font-size: 90%;
    pointer-events: none;
    transition: opacity 500ms ease-in-out, transform 0.2s ease-in-out;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    left: 50%;
    transform: translateX(-50%);
    height: fit-content;
    animation: start 150ms ease-in-out 0s 1;
    text-align: center;
    min-width: 50px;
    display: flex;
    align-items: center;
    justify-content: center;

    &.top {
      bottom: calc(100% + 5px);
    }

    &.bottom {
      top: calc(100% + 5px);
    }
  }

  @keyframes start {
    from {opacity: 0;}
    to {opacity: 1;}
  }
</style>
