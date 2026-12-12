---
layout: thtt_article
title: "Giải đáp bài «Bất phương trình vô nghiệm?» & Đề bài và lời giải một bài toán"
slug: "13-sai-lam-o-dau-bat-phuong-trinh-vo-nghiem-va-de-bai-loi-giai"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiền, Trần Quốc Tuấn"
issue: 436
month: "10"
year: 2013
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/436/13-sai-lam-o-dau-bat-phuong-trinh-vo-nghiem-va-de-bai-loi-giai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/436/photos/header-sailam.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Bất phương trình vô nghiệm?
*(Đề đăng trên TH&amp;TT số 433, tháng 7 năm 2013)*

Lời giải của bạn học sinh đó đã mắc phải một số sai lầm sau:

- **Thứ nhất:** Chưa tìm điều kiện để bất phương trình (BPT) $(1)$ có nghĩa.
- **Thứ hai:** Biến đổi $\sqrt{(x - 1)(x - 2)} = \sqrt{x - 1}\cdot\sqrt{x - 2}$; $\sqrt{(x - 1)(x - 3)} = \sqrt{x - 1}\cdot\sqrt{x - 3}$; $\sqrt{(x - 1)(x - 4)} = \sqrt{x - 1}\cdot\sqrt{x - 4}$ mà không để ý đến điều kiện $\sqrt{AB} = \sqrt{A}\cdot\sqrt{B}$ chỉ xảy ra khi $A \ge 0$ và $B \ge 0$. Chính vì các nguyên nhân trên mà bạn đó đã làm mất nghiệm của BPT đã cho.

Có thể giải lại bài toán như sau:

Điều kiện $x \ge 4$ hoặc $x \le 1$.

- Với $x \ge 4$, làm tương tự như bạn học sinh nọ, ta thấy trong trường hợp này BPT $(1)$ vô nghiệm.
- Với $x \le 1$: Dễ thấy $x = 1$ là một nghiệm của BPT $(1)$. Với $x < 1$ thì BPT $(1)$ tương đương với

$$\sqrt{1 - x}\cdot\sqrt{2 - x} + \sqrt{1 - x}\cdot\sqrt{3 - x} \le 2\sqrt{1 - x}\cdot\sqrt{4 - x} \Leftrightarrow \sqrt{2 - x} + \sqrt{3 - x} \le 2\sqrt{4 - x}$$

$$\Leftrightarrow 2\sqrt{(2 - x)(3 - x)} \le 11 - 2x \Leftrightarrow \begin{cases} x \le \dfrac{11}{2} \\ 4(x^2 - 5x + 6) \le (11 - 2x)^2 \end{cases} \Leftrightarrow \begin{cases} x \le \dfrac{11}{2} \\ x \le \dfrac{97}{24} \end{cases} \Leftrightarrow x \le \frac{97}{24}.$$

Từ đó tập nghiệm của BPT $(1)$ là $(-\infty; 1]$.

*Các bạn có lời bình tốt gửi sớm về Tòa soạn:* Mạc Phương Anh (Hà Nội), Nguyễn Đình Toàn, Võ Thị Khánh Như (Nghệ An), Nguyễn Ngọc Bảo (Đà Nẵng), Đoàn Phú Thiện (Phú Yên). *(Ngọc Hiền)*

## Đề bài và lời giải một bài toán

Trong một cuốn STK có bài toán: *Cho tam giác $ABC$ biết $B(0; 1), \; C(1; 0)$ và trực tâm $H(2; 1)$. Lập phương trình đường tròn ngoại tiếp tam giác $ABC$.* Với lời giải như sau:

Nhận xét rằng đường tròn ngoại tiếp tam giác $ABC$ đối xứng với đường tròn ngoại tiếp tam giác $HBC$ qua $BC$. Gọi $(C_1)$ là đường tròn ngoại tiếp tam giác $HBC$, nó có PT $(C_1): x^2 + y^2 - 2ax - 2by + c = 0$, với $a^2 + b^2 - c > 0$.

Từ $B, C, H$ thuộc $(C_1)$ ta nhận được hệ

$$\begin{cases} 1 - 2b + c = 0 \\ 1 - 2a + c = 0 \\ 4 + 1 - 4a - 2b + c = 0 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = 1 \\ c = 1. \end{cases}$$

Vậy đường tròn $(C_1): x^2 + y^2 - 2x - 2y + 1 = 0$ có tâm $I_1(1; 1)$ và bán kính $R_1 = 1$. Ta có $(BC): \dfrac{x}{1} + \dfrac{y}{1} = 1 \Leftrightarrow x + y - 1 = 0$. Gọi $I(x; y)$ là tâm đường tròn $(C)$ thì trung điểm $E$ của $II_1$ thuộc $BC$ và $II_1 \perp BC$:

$$\begin{cases} \dfrac{x + 1}{2} + \dfrac{y + 1}{2} - 1 = 0 \\ 1\cdot(x - 1) - 1\cdot(y - 1) = 0 \end{cases} \Leftrightarrow x = y = 0.$$

Vậy phương trình đường tròn $(C)$ cần lập là $(C): x^2 + y^2 = 1$. Bạn đọc có thể cho lời bình về đề bài và lời giải bài toán trên không?

*Trần Quốc Tuấn (GV THPT Nguyễn Đức Mậu, Quỳnh Lưu, Nghệ An)*
