<script lang="ts">
  import favicon from '$lib/assets/favicon.svg';
  import { Aside } from '$lib'
  import { Main } from '$lib'
  import '$lib/assets/style.scss';
</script>

<svelte:head>
  <link rel="icon" href={favicon} />
</svelte:head>

<div class="wrapper">
  <!-- <Aside /> -->
  <Main />
  <slot />
</div>

<style lang="scss" scoped>
  .wrapper {
    position: relative;
    display: flex;
    flex-direction: row;

    min-height: 100vh;
    min-width: 100vw;
    max-height: 100vh;
    max-width: 100vw;
  }
</style>
