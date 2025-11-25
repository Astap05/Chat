<script lang="ts">
  import { default as SImg } from './SquareImage.svelte';

  interface Props {
    caption?: string;
    images?: string[];
    assistant?: boolean;
    loading?: boolean;
  };

  let { caption, images, assistant = false, loading = false }: Props = $props()
</script>

<div class={["wrapper", assistant ? 'left' : '']}>
  <h3>
    {#if assistant}
      Assistant
    {:else}
      User
    {/if}
  </h3>
  <code>{caption}</code>
  {#if images && images.length > 0}
    <div class="images-container">
      {#each images as image}
        <SImg url={image} />
      {/each}
      {#if loading}
        <span class="loader"></span>
      {/if}
    </div>
  {/if}
</div>

<style lang="scss" scoped>
  .loader {
    position: absolute;

    width: 48px;
    height: 48px;
    border: 5px solid #FFF;
    border-bottom-color: transparent;
    border-radius: 50%;
    display: inline-block;
    box-sizing: border-box;
    animation: rotation 1s linear infinite;

    top: 5px;
    right: 5px;
  }

  .wrapper {
    position: relative;

    max-width: 600px;
    width: 100%;

    padding: 5px;
    border-radius: 5px;
    background-color: var(--neutral-bg);
    box-shadow: 0 2px 2px 0 #00000022;

    align-self: flex-end;

    display: flex;
    flex-direction: column;
    gap: 3px;

    &.left {
      align-self: flex-start;
    }

    .images-container {
      margin-top: 8px;
      display: flex;
      flex-direction: row;
      gap: 3px;
    }
  }

  @keyframes rotation {
    0% {
      transform: rotate(0deg);
    }
    100% {
      transform: rotate(360deg);
    }
  }
</style>
