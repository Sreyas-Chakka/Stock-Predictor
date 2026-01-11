import { authMiddleware } from "@clerk/nextjs";
import { NextResponse } from "next/server";

// In development, allow running without Clerk keys by bypassing auth middleware
const shouldBypassAuth =
  process.env.NODE_ENV === "development" &&
  (!process.env.NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY || !process.env.CLERK_SECRET_KEY);

export default shouldBypassAuth
  ? function middleware() {
      return NextResponse.next();
    }
  : authMiddleware({
      publicRoutes: ["/", "/sign-in", "/sign-up"],
      afterAuth(auth, req) {
        // Redirect signed-in users away from auth pages
        if (auth.userId && (req.nextUrl.pathname === "/sign-in" || req.nextUrl.pathname === "/sign-up")) {
          const dashboard = new URL("/dashboard", req.url);
          return NextResponse.redirect(dashboard);
        }
        // Redirect signed-out users to sign-in when accessing protected routes
        if (!auth.userId && !auth.isPublicRoute) {
          const signIn = new URL("/sign-in", req.url);
          return NextResponse.redirect(signIn);
        }
      },
    });

export const config = {
  matcher: ["/((?!.+\\.[\\w]+$|_next).*)", "/", "/(api|trpc)(.*)"],
};
