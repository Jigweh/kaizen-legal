# Kaizen — Privacy Policy

**Last updated: 22 December 2026**

Kaizen helps you spend less time on your phone by lowering your daily app
limits gradually and enforcing them with Apple's Screen Time system.

This policy describes what Kaizen does with information. It is written from
the app's actual behaviour, and it is short because Kaizen does very little
with your information.

## The short version

**Your screen-time data never leaves your iPhone.** Kaizen cannot see it
either. How long you spend in an app, which apps you open, when you open them
and how often you tap an app that is blocked are all handled inside Apple's
Screen Time system on your device. Apple's rules do not let Kaizen read those
figures, send them anywhere, or show them to anyone — including us. The usage
charts you see in Kaizen are drawn by Apple's own code inside a sealed view
that Kaizen embeds but cannot read.

Kaizen has **no analytics, no advertising and no tracking**, and never has.
It does have an account, and the account holds one thing: enough to put your
plan back on a new iPhone. That is set out in full below.

## What Kaizen stores on your iPhone

All of this lives in Kaizen's own storage on the device — a private app
container and an App Group that Kaizen and its two Screen Time extensions
share, so that limits can still be enforced while the app is closed. None of
it is transmitted.

- **Your first name**, as you typed it in setup, so the app can address you.
- **The apps you chose to limit.** These are stored as opaque tokens issued by
  Apple. A token is not a name or a bundle identifier: only Apple's own code
  can turn it back into an app, which is why Kaizen can show you an app's icon
  and name on screen without ever learning which app it is.
- **The daily baseline and goal you set for each app**, in minutes, and the
  weekly limits the taper calculates from them.
- **Your plan**: the date it started, its length in weeks, and the limit for
  each week.
- **Daily records of how the plan went**: how far under your limit you
  finished, how many times you tapped a blocked app, and whether you used an
  emergency unblock that day. These come from which band your usage fell into,
  reported by Apple's Screen Time system — not from any figure Kaizen can read.
- **The blocks you set up**: schedules and their hours, cool-off sessions,
  Focus Lock windows, temptation blocks, and whether the web filter is on.
- **Any website addresses you type into the web filter yourself.**
- **Your escape-hatch state**: when an emergency unblock was last used, and
  when vacation mode ends.
- **A diagnostic log of Kaizen's own enforcement**, kept on the device: the
  last 240 entries recording when limits were registered with iOS, when a day
  or week boundary passed, and when a limit was reached. It records Kaizen's
  own behaviour so that "Kaizen never blocked my apps" can be investigated. It
  contains no figures about your usage and never leaves the device. You can
  read it yourself at Settings → Privacy & data → Screen-time log.
- **Your notification preference** and the notifications Kaizen has already
  scheduled on the device.

## What Kaizen asks for and does not keep

- **Your age.** Setup asks your age once, uses it for a single on-screen
  calculation (how many years of your life your current usage adds up to), and
  does not store it. It is gone when you leave that screen. It is not sent
  anywhere.
- **Screen Time permission.** Kaizen asks for Screen Time access so it can set
  limits and shield apps. Granting it does not give Kaizen the ability to read
  your usage figures; it gives Kaizen the ability to enforce limits.
- **Notification permission**, so Kaizen can tell you when your limit is close,
  when it steps down, and before a Focus Lock starts. All notifications are
  composed and scheduled on your device. Kaizen sends no push notifications and
  has no server that could send one.

## What Kaizen does not collect

Kaizen has no analytics, no crash-reporting service, no advertising, no
tracking and no third-party SDKs of any kind. It does not collect your
location, contacts, photos, health data, identifiers for advertising, or a
device fingerprint. It does not sell or share information with anyone, because
it does not have any to sell or share.

## Subscriptions

Kaizen is a paid subscription. Payment is handled entirely by Apple through
the App Store; Kaizen never sees your payment details, card number, Apple
Account email or billing address, and has no way to.

To know whether you have an active subscription, Kaizen reads the
cryptographically signed receipt Apple stores on your device. That check runs
on the device and sends nothing. When you tap "Restore purchases", your device
asks the App Store on your behalf — that request is between your device and
Apple.

Apple's own handling of your purchase is covered by Apple's privacy policy,
not this one.

## Your account

Creating an account is required, because a subscription needs something to
attach to and because a plan is worth keeping when you change iPhone.

**What the account holds:**

- **Your email address**, or the private relay address Apple gives us if you
  use Sign in with Apple. It is how you sign in, and nothing else — we send no
  marketing, no newsletters and no email of any kind except the ones the
  sign-in system itself sends, such as a password reset you asked for.
- **Your first name**, as you typed it.
- **Your plan**: the date it started, how many weeks it runs, and the names,
  starting points and goals of the apps in it.
- **The blocks you set up**: schedules, cool-offs, Focus Lock windows, the web
  filter and the sites you typed into it.

**What the account does not hold, and will not:**

- **Any screen-time figure, ever.** Not a total, not an app, not an hour. The
  app cannot read one to send.
- **Your daily records** — how far under your limit you finished, how many
  times you tapped a blocked app, when you used an emergency unblock. They
  stay on your iPhone. Restoring a plan does not need them, and a server that
  does not hold them cannot leak them.
- **Which apps you limit.** iOS identifies an app to Kaizen with an opaque
  handle that only works on the iPhone that made it, and that Kaizen cannot
  read either. Only the name you saw on screen is stored. This is also why,
  on a new iPhone, you have to pick your apps again — we cannot do it for you.
- **Your age.** Asked once during setup, used for one calculation on screen,
  never stored anywhere.

Your password is never stored by us in a readable form; the sign-in system
keeps a cryptographic hash of it. If you use Sign in with Apple there is no
password at all.

**Where it is kept.** On Supabase, which runs on Amazon Web Services in Ohio,
in the United States. Supabase processes this data on our instructions under
its data processing agreement and does not use it for anything of its own.

**How long.** Until you delete it. There is no retention schedule and no
archive — deletion is immediate and total.

## Deleting your account

**"Delete my account and data" in Settings does both.** It is one control
because they are one thing: your account is deleted from our server, and
everything on this iPhone is erased with it — your plan, goals, daily records,
blocks and diagnostic log — and every limit Kaizen is enforcing is lifted.

If you signed in with Apple, deleting also tells Apple to revoke Kaizen's
access, so the app stops appearing under Settings → Apple Account → Sign in
with Apple. To make that possible, your iPhone keeps one token from Apple in
its Keychain from the moment you sign in. It is used for nothing else, it is
never sent anywhere but Apple, and it goes when your account does.

Two things it does not do, which you should know before you tap it:

- **It does not cancel your subscription.** Apple bills that, not us, and only
  you can cancel it: Settings → Apple Account → Subscriptions. Deleting your
  Kaizen account while a subscription is running means you keep being charged.
- **It cannot be undone.** There is no copy anywhere to restore from.

## If you are in the UK or Europe

The UK GDPR and the EU GDPR give you rights over your data, and they apply to
the account described above.

- **Our lawful basis** is the contract between us: we hold your email address
  and your plan in order to provide the app you are paying for.
- **Your rights**: to see what we hold, to correct it, to delete it, to get a
  copy of it, and to object to how it is used. Deletion is in the app and is
  immediate; for anything else, write to the address at the bottom and we will
  answer within a month.
- **Transfers.** Your data is stored in the United States, as described above.
  Supabase's terms and data processing agreement, which govern that transfer,
  are being updated with effect from **1 January 2027**, and we will be on the
  updated agreement from that date.
- **Age.** Because an account means we hold an email address, accounts can
  only be created in the EU and EEA from the age of **16**. Everywhere else
  the minimum age is 13. Which one applies is decided by the country of your
  App Store account.
- **Complaints** go to your national data protection authority, or to the ICO
  if you are in the UK.

## Children

Kaizen is not directed to children. It is for people aged 13 and over — 16 in
the EU and EEA, as described above — and setup will not continue if a younger
age is entered. We do not knowingly hold information from anyone below the
minimum age for their country. If you believe a child has created an account,
write to the address below and we will delete it.

## Deleting your information

Everything Kaizen holds is on your iPhone, so you control it:

- **Settings → Delete my account and data** erases both sides at once, as
  described above.
- **Deleting the app** removes Kaizen's own storage from the iPhone, including
  the App Group. It does **not** delete your account — use the control above
  for that, and cancel your subscription with Apple separately.

## Changes to this policy

If what the app does changes, this policy changes with it, and the date at the
top changes too.

## Contact

Questions about this policy, or about what Kaizen holds: **support.kaizenapp@gmail.com**

Kaizen is published by **Wonun Igweh**.
