---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 543 & Đáp án nào?"
slug: "14-sai-lam-o-dau-dap-an-nao"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Anh Vũ"
issue: 547
month: 1
year: 2023
magazine_pages: "47"
lang: vi
permalink: /thtt/547/14-sai-lam-o-dau-dap-an-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: LỜI GIẢI CÓ ĐÚNG KHÔNG?
*(Đề đăng trên TH&TT số 543, tháng 9 năm 2022)*

**Phân tích sai lầm.** Ta có: $0 < x < \dfrac{3\pi}{4} \iff 0 < 2x < \dfrac{3\pi}{2}$, mà $\cos 2x = \dfrac{4}{5}$ suy ra $0 < 2x < \dfrac{\pi}{2} \iff 0 < x < \dfrac{\pi}{4} \Rightarrow 0 < \tan x < 1$.

**Lời giải đúng như sau.**

- **Cách 1.** Ta có $\tan^2 x = \dfrac{1 - \cos 2x}{1 + \cos 2x}$. Khi đó, với $\cos 2x = \dfrac{4}{5}$ ta được:
$$\tan^2 x = \frac{1 - \frac{4}{5}}{1 + \frac{4}{5}} = \frac{1}{9}.$$
Mà $0 < 2x < \dfrac{3\pi}{2},\ \cos 2x = \dfrac{4}{5}$ suy ra $0 < 2x < \dfrac{\pi}{2} \iff 0 < x < \dfrac{\pi}{4} \Rightarrow 0 < \tan x < 1$. Vậy $\tan x = \dfrac{1}{3}$.

- **Cách 2.** Ta có $\cos^2 x = \dfrac{1 + \cos 2x}{2}$. Khi đó, với $\cos 2x = \dfrac{4}{5}$ ta được $\cos^2 x = \dfrac{1 + \frac{4}{5}}{2} = \dfrac{9}{10}$. Lại có $\tan^2 x = \dfrac{1}{\cos^2 x} - 1$, suy ra $\tan^2 x = \dfrac{1}{\frac{9}{10}} - 1 = \dfrac{1}{9}$.
Mà $0 < 2x < \dfrac{3\pi}{2},\ \cos 2x = \dfrac{4}{5}$ suy ra $0 < 2x < \dfrac{\pi}{2} \iff 0 < x < \dfrac{\pi}{4} \Rightarrow 0 < \tan x < 1$. Vậy $\tan x = \dfrac{1}{3}$.

- **Cách 3.** Ta có $\cos 2x = \dfrac{1 - \tan^2 x}{1 + \tan^2 x}$. Khi đó, với $\cos 2x = \dfrac{4}{5}$ ta được $\dfrac{1 - \tan^2 x}{1 + \tan^2 x} = \dfrac{4}{5} \iff \tan^2 x = \dfrac{1}{9}$.
Mà $0 < 2x < \dfrac{3\pi}{2},\ \cos 2x = \dfrac{4}{5}$ suy ra $0 < 2x < \dfrac{\pi}{2} \iff 0 < x < \dfrac{\pi}{4} \Rightarrow 0 < \tan x < 1$. Vậy $\tan x = \dfrac{1}{3}$.

*Nhận xét.* Bạn Nguyễn Hoàng Anh Thư (10 Toán 2, THPT chuyên Quốc học Huế, Thừa Thiên Huế) và bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã phát hiện đúng sai lầm và đưa ra lời giải như ở cách 1 trên. Xin hoan nghênh hai bạn.
— *KIHIVI*

---

## ĐÁP ÁN NÀO?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/ill-dap-an-nao.webp' | relative_url }}" alt="Minh họa Đáp án nào?">
</figure>

Trong giờ bài tập tại lớp 12 Văn, thầy giáo có nêu bài toán sau:

*Cho hàm số $y = \dfrac{x - 2}{x^2 - 2x + m}$. Có bao nhiêu giá trị $m$ để đồ thị hàm số có đúng một tiệm cận đứng?*
- **A.** $1$
- **B.** $2$
- **C.** $3$
- **D.** $0$

Sau vài phút suy nghĩ, bạn *Cẩm Tú* xung phong lên bảng giải, sau đây là lời giải của bạn *Cẩm Tú*:

**Lời giải:** Ta biết, $x = x_0$ là một tiệm cận đứng của đồ thị hàm số $y = \dfrac{x - 2}{x^2 - 2x + m}$ khi
$$\lim_{x \to x_0^+} \frac{x - 2}{x^2 - 2x + m} = \pm\infty \quad \text{hoặc} \quad \lim_{x \to x_0^-} \frac{x - 2}{x^2 - 2x + m} = \pm\infty$$
$\Rightarrow x_0$ là một nghiệm của phương trình $x^2 - 2x + m = 0$ $(1)$.

Do đó, đồ thị hàm số có đúng một tiệm cận đứng khi PT $(1)$ có đúng một nghiệm, điều này tương đương với PT $(1)$ có nghiệm kép $\iff \Delta' = 1 - m = 0 \iff m = 1$.

Với $m = 1$ ta có $y = \dfrac{x - 2}{x^2 - 2x + 1}$ và $\lim_{x \to 1} \dfrac{x - 2}{x^2 - 2x + 1} = -\infty \Rightarrow x = 1$ là tiệm cận đứng duy nhất của đồ thị hàm số đã cho. Vậy $m = 1$ thỏa mãn yêu cầu bài toán. Chọn đáp án **A**.

Sau khi giải xong, các bạn trong lớp 12 Văn tỏ thái độ đồng ý với lời giải của bạn *Cẩm Tú*. Thầy giáo hỏi: *Các bạn có nghi ngờ gì về lời giải của bạn Cẩm Tú không?* Cả lớp trả lời đồng thanh: *Đúng rồi ạ.*

**Ý kiến của bạn thế nào?**
— *Nguyễn Anh Vũ (GV THPT chuyên Chu Văn An, Bình Định)*
