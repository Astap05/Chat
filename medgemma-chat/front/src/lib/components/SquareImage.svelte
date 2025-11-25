<script lang="ts">
  interface Props {
    size?: string;
    url: string;
    alt?: string;
  };

  let { size = "100", url, alt }: Props = $props();
</script>

<img
  style={`width: ${size}px; height: ${size}px;`}
  src={url}
  alt={alt}
>

<style lang="scss" scoped>
  img {
    aspect-ratio: 1/1;
    border-radius: 5px;
    object-fit: cover;
    object-position: center;
  }
</style>
