---
layout: post
title: "Tích của một vector với một số"
chapter: '37'
order: 3
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Định nghĩa tích k·a, điều kiện ba điểm thẳng hàng qua vector và công thức trung điểm, trọng tâm tam giác."
---

Nhân một vector $\vec{a}$ với số $k = 2$ là kéo dài mũi tên ra gấp đôi theo cùng hướng; nhân với $k = -0{,}5$ là thu ngắn lại một nửa và quay ngược đầu lại. Nhờ phép toán đơn giản này, ta có thể biểu diễn bất kì điểm nào trên đường thẳng hay mặt phẳng bằng đại số!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định hướng và độ dài của vector $k\vec{a}$;
- chứng minh **ba điểm thẳng hàng** (hoặc hai đường thẳng song song) bằng điều kiện cùng phương $\vec{b} = k\vec{a}$;
- vận dụng công thức **trung điểm** và **trọng tâm tam giác** để phân tích một vector theo hai vector không cùng phương.

</div>

## Tích $k\vec{a}$ và điều kiện cùng phương

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích của số thực $k$ với vector $\vec{a}$).** Với $k \in \mathbb{R}$ và $\vec{a} \neq \vec{0}$, vector $k\vec{a}$ có:
- **Độ dài:** $\lvert k\vec{a} \rvert = \lvert k \rvert \cdot \lvert \vec{a} \rvert$.
- **Hướng:** cùng hướng với $\vec{a}$ nếu $k > 0$, ngược hướng với $\vec{a}$ nếu $k < 0$. (Nếu $k = 0$ hoặc $\vec{a} = \vec{0}$ thì $k\vec{a} = \vec{0}$.)
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Điều kiện thẳng hàng).** Hai vector $\vec{a}$ và $\vec{b}$ ($\vec{a} \neq \vec{0}$) **cùng phương** khi và chỉ khi tồn tại số thực $k$ sao cho $\vec{b} = k\vec{a}$.
Đặc biệt: ba điểm $A, B, C$ **thẳng hàng** $\iff \overrightarrow{AB} = k\overrightarrow{AC}$ ($k \neq 0$).
</div>

**Hệ thức trung điểm & trọng tâm với điểm $M$ tuỳ ý:**
- $I$ là trung điểm $AB \iff \overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}$.
- $G$ là trọng tâm $\triangle ABC \iff \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG}$.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ có $M$ là trung điểm $BC$ và $G$ là trọng tâm. Biểu diễn $\overrightarrow{AG}$ theo $\overrightarrow{AB}$ và $\overrightarrow{AC}$.

Vì $M$ là trung điểm $BC$ nên $\overrightarrow{AB} + \overrightarrow{AC} = 2\overrightarrow{AM}$.
Vì $G$ là trọng tâm nên $\overrightarrow{AG} = \dfrac{2}{3}\overrightarrow{AM} = \dfrac{2}{3} \cdot \dfrac{1}{2}(\overrightarrow{AB} + \overrightarrow{AC}) = \dfrac{1}{3}(\overrightarrow{AB} + \overrightarrow{AC})$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho $I$ là trung điểm đoạn $AB$, khẳng định nào đúng: $\overrightarrow{AB} = 2\overrightarrow{AI}$ hay $\overrightarrow{AB} = -2\overrightarrow{IA}$?

<details>
<summary>Đáp án</summary>

$\overrightarrow{AB} = 2\overrightarrow{AI}$ đúng (cùng hướng và dài gấp đôi). Còn $\overrightarrow{AB} = -2\overrightarrow{IA} = 2\overrightarrow{AI}$ cũng đúng!

</details>

**Bài tập 2 (Thông hiểu).** Cho $\triangle ABC$, gọi $D$ là điểm thoả mãn $\overrightarrow{BD} = \dfrac{1}{3}\overrightarrow{BC}$. Biểu diễn $\overrightarrow{AD}$ theo $\overrightarrow{AB}$ và $\overrightarrow{AC}$.

<details>
<summary>Đáp án</summary>

$\overrightarrow{AD} = \overrightarrow{AB} + \overrightarrow{BD} = \overrightarrow{AB} + \dfrac{1}{3}\overrightarrow{BC} = \overrightarrow{AB} + \dfrac{1}{3}(\overrightarrow{AC} - \overrightarrow{AB}) = \dfrac{2}{3}\overrightarrow{AB} + \dfrac{1}{3}\overrightarrow{AC}$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$ có trọng tâm $G$, gọi $I$ là trung điểm $AG$ và $K$ thuộc $AC$ sao cho $AK = \dfrac{1}{5}AC$. Chứng minh $B, I, K$ thẳng hàng.

<details>
<summary>Đáp án</summary>

Ta có $\overrightarrow{BI} = \overrightarrow{BA} + \overrightarrow{AI} = -\overrightarrow{AB} + \dfrac{1}{2}\overrightarrow{AG} = -\overrightarrow{AB} + \dfrac{1}{6}(\overrightarrow{AB} + \overrightarrow{AC}) = -\dfrac{5}{6}\overrightarrow{AB} + \dfrac{1}{6}\overrightarrow{AC} = \dfrac{1}{6}(-5\overrightarrow{AB} + \overrightarrow{AC})$.
Lại có $\overrightarrow{BK} = \overrightarrow{BA} + \overrightarrow{AK} = -\overrightarrow{AB} + \dfrac{1}{5}\overrightarrow{AC} = \dfrac{1}{5}(-5\overrightarrow{AB} + \overrightarrow{AC})$.
Suy ra $\overrightarrow{BI} = \dfrac{5}{6}\overrightarrow{BK}$, nên $B, I, K$ thẳng hàng!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\overrightarrow{AB} = k\overrightarrow{AC} \implies A, B, C$ thẳng hàng.
- Trung điểm: $\overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}$; Trọng tâm: $\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG}$.
</div>
