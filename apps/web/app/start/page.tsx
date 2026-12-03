export const metadata = { title: "Try Furnace Studio · Furnace" };
import { TryStudio } from "@/components/download/pages";
import { readInstaller } from "@/lib/download-release";
export default function StartPage() { return <TryStudio installer={readInstaller()}/>; }
