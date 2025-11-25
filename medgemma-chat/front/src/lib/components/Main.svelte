<script lang="ts">
  import { default as Button } from './Button.svelte';
  import { default as Input } from './Input.svelte';
  import { default as Tooltip } from './Tooltip.svelte';
  import { default as TextArea } from './TextArea.svelte';
  import { default as Message } from './Message.svelte';
  import { default as SImg } from './SquareImage.svelte';
  import { caption, messages, images, actions, isLoading, error } from '$lib/store';
  import { onMount } from 'svelte';

  let fileInput: HTMLInputElement;
  let disabled = $derived(
    $isLoading
    || !$caption
    || ( $caption.length === 0
    && $images.length === 0 )
  )

  async function handleSend() {
    if ($isLoading) return

    const promise = actions.sendMessage($caption, $images);

    $caption = '';
    $images = [];

    await promise;
  }

  onMount(async () => {
    await actions.loadHistory();
  });

  function addImage() {
    fileInput.click();
  }

  function handleImageSelect(event: Event) {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files.length > 0) {
      const newImages = Array.from(input.files);
      $images = [...$images, ...newImages];

      input.value = '';
    }
  }

  function removeImage(index: number) {
    $images = $images.filter((_, i) => i !== index);
  }
</script>

<article>
  <input
    type="file"
    id="image"
    bind:this={fileInput}
    onchange={handleImageSelect}
    style="display: none;"
    accept="image/*"
  >

  <main>
    {#if $error}
      <div class="error-message">
        <p><strong>Ошибка:</strong> {$error}</p>
        <button onclick={() => actions.clearError()}>Закрыть</button>
      </div>
    {/if}
    {#each $messages as message}
      <Message
        caption={message.caption}
        images={message.images}
        assistant={message.owner==="assistant"}
        loading={message.loading}
      />
    {/each}
  </main>

  {#if $images.length > 0}
    <div class="images">
      <div class="images-inner">
        {#each $images as image, i}
          <div class="image-container">
            <SImg url={URL.createObjectURL(image)} />
            <div class="button-wrapper">
              <Button
                icon="heroicons:x-mark-16-solid"
                color="error"
                size="xs"
                onclick={() => removeImage(i)}
              />
            </div>
          </div>
        {/each}
      </div>
    </div>
  {/if}

  <footer>
    <div class="footer-inner">
      <TextArea filled filledv bind:value={$caption} />

      <div class="column">
        <Tooltip caption="Send" position="top" disabled={disabled}>
          <Button
            icon="heroicons:paper-airplane-20-solid"
            size="xl"
            onclick={handleSend}
            disabled={disabled}
          />
        </Tooltip>
        <Tooltip caption="Attach image" position="top">
          <Button icon="heroicons:paper-clip-16-solid" size="xl" onclick={addImage} />
        </Tooltip>
      </div>
    </div>
  </footer>
</article>

<style lang="scss" scoped>
  article {
    display: flex;
    flex-direction: column;

    width: 100%;
    min-height: 100vh;
    overflow: hidden;
    align-items: center;
    background-color: var(--body-bg-1);

    main {
      height: 100%;
      width: 100%;
      max-width: 1100px;
      display: flex;
      flex-direction: column;
      gap: 20px;
      background-color: var(--body-bg-1);
      padding: 5px;

      overflow-y: auto;

      .error-message {
        background-color: #fee2e2;
        border: 1px solid #fca5a5;
        border-radius: 4px;
        padding: 12px;
        color: #991b1b;
        margin-bottom: 10px;

        p {
          margin: 0 0 8px 0;
        }

        button {
          background-color: #dc2626;
          color: white;
          border: none;
          border-radius: 4px;
          padding: 6px 12px;
          cursor: pointer;

          &:hover {
            background-color: #b91c1c;
          }
        }
      }
    }

    .images {
      flex-shrink: 0;
      display: inline-flex;
      gap: 5px;
      padding: 5px;
      overflow-x: auto;
      width: 100%;
      width: 100%;
      height: max-content;
      justify-content: center;
      background-color: var(--body-bg-1);

      .images-inner {
        display: inline-flex;
        gap: 5px;

        width: 100%;
        max-width: 1100px;

        .image-container {
          position: relative;

          .button-wrapper {
            position: absolute;

            right: 1px;
            top: 1px;

            opacity: 0.6;

            &:hover, &:active {
              opacity: 1.0;
            }
          }
        }
      }
    }

    footer {
      flex-shrink: 0;
      background-color: var(--body-bg-1);
      width: 100%;
      height: max-content;
      display: flex;
      gap: 5px;
      justify-content: center;
      align-items: start;

      .footer-inner {
        width: 100%;
        max-width: 1100px;
        height: 100%;
        display: flex;
        justify-content: center;
        align-items: start;
        gap: 5px;
        padding: 5px;

        .column {
          display: flex;
          flex-direction: column;
          gap: 5px;
        }
      }
    }
  }

</style>
