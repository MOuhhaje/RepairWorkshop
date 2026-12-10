'use client';

import { Button as BaseButton } from '@base-ui/react/button';
import type { ComponentProps } from 'react';
import { cn } from '@/shared/utils/cn';

// Local foundation primitive, not generated shadcn registry code.
type Props = Omit<ComponentProps<typeof BaseButton>, 'className'> & { className?: string };

export function Button({ className, type = 'button', ...props }: Props) {
  return (
    <BaseButton
      {...props}
      type={type}
      className={cn(
        'inline-flex min-h-11 items-center justify-center rounded-md bg-primary px-4 py-2 text-sm font-medium text-primary-foreground',
        'hover:opacity-90 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring disabled:opacity-50',
        className,
      )}
    />
  );
}
