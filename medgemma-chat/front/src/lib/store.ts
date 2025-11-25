import { type Writable, writable } from "svelte/store";
import { type ChatMessage, get_history, post_message } from "./api";

export const caption: Writable<string | undefined> = writable(undefined);
export const images: Writable<File[]> = writable([]);
export const messages: Writable<ChatMessage[]> = writable([]);
export const isLoading: Writable<boolean> = writable(false);
export const error: Writable<string | null> = writable(null);
export const actions = {
  async loadHistory() {
    isLoading.set(true);
    error.set(null);

    try {
      const result = await get_history();

      if (result.data) {
        messages.set(result.data);
      } else if (result.error) {
        error.set(result.error);
      }
    } catch (err) {
      error.set("Failed to load history");
    } finally {
      isLoading.set(false);
    }
  },

  async sendMessage(message?: string, images: File[] = []) {
    isLoading.set(true);
    error.set(null);

    try {
      const userMessage: ChatMessage = {
        owner: "user",
        caption: message,
        images: images.map((img) => URL.createObjectURL(img)),
        loading: true,
      };

      messages.update((msgs) => [...msgs, userMessage]);

      const result = await post_message(message, images);

      if (result.data) {
        messages.update((msgs) => {
          const newMsgs = [...msgs];
          if (result.data) {
            newMsgs.pop();
            newMsgs.push(userMessage);
            newMsgs.push(result.data);
          }
          return newMsgs;
        });
      } else if (result.error) {
        messages.update((msgs) => msgs.slice(0, -1));
        error.set(result.error);
        console.error("API Error:", result.error, "Status:", result.status);
      } else {
        // No data and no error - unexpected state
        messages.update((msgs) => msgs.slice(0, -1));
        error.set("Unexpected response from server");
        console.error("Unexpected API response:", result);
      }
    } catch (err) {
      messages.update((msgs) => msgs.slice(0, -1));
      const errorMsg = err instanceof Error ? err.message : "Failed to send message";
      error.set(errorMsg);
      console.error("Exception sending message:", err);
    } finally {
      isLoading.set(false);
    }
  },

  clearError() {
    error.set(null);
  },
};
