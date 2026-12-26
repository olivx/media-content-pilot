type JsonOperation =
  { method: "GET" } | { method: "POST" | "PUT"; body: object };

export async function fetchStudioJson<T>(
  path: string,
  operation: JsonOperation,
): Promise<T> {
  const result = await fetch(`/api${path}`, {
    method: operation.method,
    ...(operation.method !== "GET" && {
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(operation.body),
    }),
  });
  const data = await result.json().catch(() => null);
  if (!result.ok || data === null) {
    const message =
      typeof data?.detail === "string"
        ? data.detail
        : "Studio request failed. Check the API and retry.";
    throw new Error(message);
  }
  return data;
}
