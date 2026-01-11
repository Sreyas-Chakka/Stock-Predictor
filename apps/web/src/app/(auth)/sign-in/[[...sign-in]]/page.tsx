import { SignIn } from "@clerk/nextjs";
import { isAuthEnabled } from "@/lib/authConfig";

export default function SignInPage() {
  const enabled = isAuthEnabled();
  return (
    <div className="flex min-h-screen items-center justify-center bg-gray-50">
      {enabled ? (
        <SignIn afterSignInUrl="/dashboard" signUpUrl="/sign-up" />
      ) : (
        <div className="rounded-md border bg-white p-6 shadow-sm">
          <h2 className="text-lg font-semibold">Authentication Disabled</h2>
          <p className="mt-2 text-sm text-gray-600">
            Clerk keys are not configured in development. Add
            <code className="mx-1">NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY</code> and
            <code className="mx-1">CLERK_SECRET_KEY</code> to <code>.env.local</code> to enable sign in.
          </p>
        </div>
      )}
    </div>
  );
}
