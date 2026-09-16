import type { RequestEvent } from '@sveltejs/kit';

declare global {
  namespace App {
    interface Locals {
      user?: {
        email: string;
        roles: string[];
      };
    }
  }
}

export {};
