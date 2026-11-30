import * as React from "react"
import { cva, type VariantProps } from "class-variance-authority"

const badgeVariants = cva("story-badge", {
  variants: { variant: {
    default: "story-badge-solid", secondary: "story-badge-secondary",
    destructive: "story-badge-destructive", outline: "story-badge-outline",
  } }, defaultVariants: { variant: "default" },
})
export interface BadgeProps extends React.HTMLAttributes<HTMLDivElement>, VariantProps<typeof badgeVariants> {}
export function Badge({ className, variant, ...props }: BadgeProps) {
  return <div className={badgeVariants({ variant, className })} {...props} />
}
export { badgeVariants }
