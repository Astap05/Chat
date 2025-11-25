<script lang="ts">
  import { default as Button } from './Button.svelte'
  import { default as Input } from './Input.svelte'
  import { default as Tooltip } from './Tooltip.svelte'

  let hidden = $state(false);
  let showHideIcon = $derived(
    hidden ? 'heroicons:arrow-right-on-rectangle-20-solid': 'heroicons:arrow-left-end-on-rectangle-20-solid'
  );
  let buttonSize = $derived( hidden ? 'lg' : 'md' );

  function slideColors() {
    const value = colors.shift();
    if (value) colors.push(value);
  }

  function toggleHide() {
    hidden = !hidden;
  }

  let chatTitles = [
    "Chat",
    "Another chat",
    "Chat",
    "Chat",
    "Chat",
    "Chat",
    "Chat",
    "Chat",
    "Chat",
    "Chat",
    "Chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Chat",
    "Chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Chat",
    "Chat",
    "Chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Chat",
    "Chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Chat",
    "Chat",
    "Chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Another chat",
    "Another chat",
  ]

</script>

<aside class:hidden={hidden}>
  <article>
    <header>
      {#if !hidden}
        <Tooltip caption="Search for existing chat" filled>
          <Input filled color="primary" icon="heroicons:magnifying-glass-20-solid" />
        </Tooltip>
      {/if}
      <Tooltip caption="New chat" filled={hidden}>
        <Button
          icon="heroicons:plus-small-solid"
          color="primary"
          size={buttonSize}
          filled={hidden}
        />
      </Tooltip>
    </header>

    <main>
      {#if !hidden}
        {#each chatTitles as title}
        <Button
          size={buttonSize}
          caption={title}
          filled
        />
        {/each}
      {/if}
    </main>

    <footer>
      {#if !hidden}
        <button type="button" class="source-code-url" aria-label="Source code">source code</button>
      {/if}
      <Tooltip
        caption={hidden ? 'show' : 'hide'}
        filled={hidden}
        position="top"
      >
        <Button
          color="primary"
          icon={showHideIcon}
          size={buttonSize}
          filled={hidden}
          onclick={toggleHide}
        />
      </Tooltip>
    </footer>
  </article>
</aside>

<style lang="scss" scoped>
  aside {
    max-width: 300px;
    width: 100%;
    flex-shrink: 0;
    max-height: 100vh;

    transition: width 300ms ease-in-out;

    &.hidden {
      width: 50px;
    }
  }

  article {
    width: 100%;
    height: 100%;
    background-color: var(--body-bg-1);
    display: flex;
    flex-direction: column;
    gap: 0px;

    header {
      display: flex;
      flex-direction: row;
      flex-wrap: nowrap;
      gap: 5px;
      padding: 5px;
      justify-content: end;
    }

    main {
      height: 100%;
      display: flex;
      flex-direction: column;
      gap: 5px;
      padding: 5px;
      overflow-y: scroll;
    }

    footer {
      display: flex;
      flex-direction: row;
      flex-wrap: nowrap;
      gap: 5px;
      padding: 5px;
      justify-content: end;
    }
  }

  .source-code-url {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: start;
    padding-left: 5px;
    background: none;
    border: none;
    color: var(--primary-fg);
    text-decoration: none;
    font-size: 100%;
    font-weight: 700;
    cursor: pointer;
    font-family: inherit;

    &:hover {
      opacity: 0.8;
    }
  }

</style>
