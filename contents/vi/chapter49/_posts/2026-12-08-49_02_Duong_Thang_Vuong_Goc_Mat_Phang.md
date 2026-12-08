---
layout: post
title: "Đường thẳng vuông góc với mặt phẳng"
chapter: '49'
order: 2
lang: vi
categories:
- chapter49
lesson_type: required
excerpt: "Điều kiện đường thẳng vuông góc với mặt phẳng, định lí ba đường vuông góc và phép chiếu vuông góc."
---

Một cột cờ dựng thẳng đứng vuông góc với mặt sân bằng phẳng: không chỉ vuông góc với một vạch kẻ mà vuông góc với **mọi đường thẳng** trên mặt sân đi qua chân cột. Nhưng khi kiểm tra bằng thước thợ xây, ta chỉ cần đặt thước vuông góc theo **hai phương cắt nhau** là đủ khẳng định cột cờ thẳng đứng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- chứng minh một đường thẳng **vuông góc với mặt phẳng** ($d \perp (P)$) bằng cách chỉ ra $d$ vuông góc với **hai đường thẳng cắt nhau** nằm trong $(P)$;
- suy ra $d$ vuông góc với **mọi** đường thẳng nằm trong $(P)$;
- phát biểu và áp dụng **định lí ba đường vuông góc**.

</div>

## Điều kiện đường thẳng vuông góc mặt phẳng

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu hiệu $d \perp (P)$).** Nếu đường thẳng $d$ **vuông góc với hai đường thẳng cắt nhau** $a$ và $b$ cùng nằm trong mặt phẳng $(P)$ thì $d$ **vuông góc với mặt phẳng $(P)$** ($d \perp (P)$), và khi đó $d$ vuông góc với **mọi đường thẳng** nằm trong $(P)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Định lí ba đường vuông góc).** Cho đường thẳng $a$ nằm trong mặt phẳng $(P)$ và đường thẳng $b$ không nằm trong $(P)$ (không vuông góc với $(P)$), gọi $b'$ là **hình chiếu vuông góc** của $b$ lên $(P)$. Khi đó:

$$a \perp b \iff a \perp b'.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mẫu hình chóp có cạnh bên $SA \perp$ đáy).** Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$ và đáy $ABCD$ là hình vuông. Chứng minh:
a) $BC \perp (SAB)$; $\quad$ b) $BD \perp SC$.

**Lời giải.**
a) Ta có $BC \perp AB$ (hình vuông $ABCD$) và $BC \perp SA$ (vì $SA \perp (ABCD)$). Mà $AB$ và $SA$ cắt nhau tại $A$ trong $(SAB)$, nên $BC \perp (SAB)$.
b) Trong mặt phẳng đáy $(ABCD)$, $BD \perp AC$ (hai đường chéo hình vuông). Lại có $BD \perp SA$ ($SA \perp$ đáy), nên $BD \perp (SAC)$. Vì $SC \subset (SAC)$ nên **$BD \perp SC$**!
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Để chứng minh $SA \perp (ABC)$, bạn An chỉ ra $SA \perp AB$ và $SA \perp CD$ với $CD \parallel AB$. Cách làm của An đúng hay sai?

<details>
<summary>Đáp án</summary>

**Sai!** Vì $AB$ và $CD$ song song (không cắt nhau), nên hai điều kiện này thực chất chỉ là một. Phải chứng minh $SA$ vuông góc với **hai đường thẳng cắt nhau** trong $(ABC)$ (ví dụ $AB$ và $AC$).

</details>

**Bài tập 2 (Thông hiểu).** Cho hình chóp $S.ABC$ có $SA \perp (ABC)$ và $\triangle ABC$ vuông tại $B$. Chứng minh $BC \perp SB$.

<details>
<summary>Đáp án</summary>

$BC \perp AB$ (GT) và $BC \perp SA$ ($SA \perp (ABC)$) $\implies BC \perp (SAB) \implies BC \perp SB$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình chóp $S.ABCD$ có $SA \perp (ABCD)$, đáy $ABCD$ là hình thoi. Chứng minh $BD \perp SC$.

<details>
<summary>Đáp án</summary>

Vì $ABCD$ là hình thoi nên hai đường chéo vuông góc: $BD \perp AC$.
Mà $BD \perp SA$ ($SA \perp (ABCD)$) $\implies BD \perp (SAC) \implies BD \perp SC$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Chiến thuật kinh điển chứng minh $a \perp b$ trong không gian:** chứng minh $a$ vuông góc với mặt phẳng $(P)$ chứa $b$!
</div>
