import type { ReactNode } from "react";
import "./workspace.css";

export default function Layout({ children }: { children: ReactNode }) {
  return <html lang="en"><body><nav aria-label="Workspace"><strong>ValidTrace</strong>
    <a href="#projects">Projects</a><a href="#assurance">Test assurance</a>
  </nav><main>{children}</main></body></html>;
}
