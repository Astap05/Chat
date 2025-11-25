import { config } from '$lib/config';

const BASE_URL = config.api.baseUrl;

export interface ChatMessage {
  owner: "user" | "assistant" | "system";
  caption?: string;
  images?: string[];
  loading: boolean;
}

interface RawChatMessage {
  owner: "user" | "assistant" | "system";
  caption?: string;
  images?: string[];
}

interface ApiResponse<T> {
  data?: T;
  error?: string;
  status: number;
}

function rawMsgToMsg(raw: RawChatMessage, loading: boolean): ChatMessage {
  return {
    owner: raw.owner,
    caption: raw.caption,
    images: raw.images,
    loading: loading,
  }
}

export async function get_history(): Promise<ApiResponse<ChatMessage[]>> {
  try {
    const response = await fetch(`${BASE_URL}/history`, {
      method: "GET",
      credentials: "include",
    });

    const data = await response.json();

    if (!response.ok)
      return {
        error: data.detail || "Request failed",
        status: response.status,
      };

    let processed_data: ChatMessage[] = []

    data.forEach((part: RawChatMessage) => {
      processed_data.push(rawMsgToMsg(part, false))
    });

    return {
      data: processed_data,
      status: response.status,
    };
  } catch (error) {
    return {
      error: error instanceof Error ? error.message : "Unknown error",
      status: 0,
    };
  }
}

export async function post_message(
  message?: string,
  images: File[] = [],
): Promise<ApiResponse<ChatMessage>> {
  const formData = new FormData();

  if (!message && images.length === 0)
    return {
      error: "Input not provided",
      status: 0,
    };

  if (message) formData.append("message", message);

  images.forEach((image) => {
    formData.append("images", image);
  });

  try {
    console.log("Sending message to:", `${BASE_URL}/message`);
    const response = await fetch(`${BASE_URL}/message`, {
      method: "POST",
      credentials: "include",
      body: formData,
    });

    console.log("Response status:", response.status);

    const data = await response.json();
    console.log("Response data:", data);

    if (!response.ok) {
      console.error("API error:", data);
      return {
        error: data.detail || `Request failed with status ${response.status}`,
        status: response.status,
      };
    }

    return {
      data: rawMsgToMsg(data, false),
      status: response.status,
    };
  } catch (error) {
    console.error("Fetch error:", error);
    return {
      error: error instanceof Error ? error.message : "Unknown error",
      status: 0,
    };
  }
}
