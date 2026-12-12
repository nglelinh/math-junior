---
layout: thtt_article
title: "Sai lầm ở đâu? – Đáp án nào?"
slug: "14-sai-lam-o-dau-dap-an-nao"
section: "Sai lầm ở đâu? – Đáp án nào?"
author: "KIHIVI – Nguyễn Anh Vũ"
issue: 547
month: 1
year: 2023
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/547/14-sai-lam-o-dau-dap-an-nao/
---

## Sai lầm ở đâu? — Giải đáp: Lời giải có đúng không?
*(Đề đăng trên TH&TT số 543, tháng 9 năm 2022)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

**Phân tích sai lầm.** Ta có $0 < x < \dfrac{3\pi}{4} \Leftrightarrow 0 < 2x < \dfrac{3\pi}{2}$, mà $\cos 2x = \dfrac{4}{5}$ suy ra $0 < 2x < \dfrac{\pi}{2} \Leftrightarrow 0 < x < \dfrac{\pi}{4} \Rightarrow 0 < \tan x < 1$.

**Lời giải đúng như sau.**

- *Cách 1.* Ta có $\tan^2 x = \dfrac{1 - \cos 2x}{1 + \cos 2x} = \dfrac{1 - \frac{4}{5} }{1 + \frac{4}{5} } = \dfrac{1}{9}$. Mà $0 < 2x < \dfrac{3\pi}{2},\ \cos 2x = \dfrac{4}{5}$ suy ra $0 < 2x < \dfrac{\pi}{2} \Leftrightarrow 0 < x < \dfrac{\pi}{4} \Rightarrow 0 < \tan x < 1$. Vậy $\tan x = \dfrac{1}{3}$.
- *Cách 2.* Ta có $\cos^2 x = \dfrac{1 + \cos 2x}{2} = \dfrac{9}{10}$. Lại có $\tan^2 x = \dfrac{1}{\cos^2 x} - 1 = \dfrac{10}{9} - 1 = \dfrac{1}{9}$. Do $0 < \tan x < 1$ nên $\tan x = \dfrac{1}{3}$.
- *Cách 3.* Ta có $\cos 2x = \dfrac{1 - \tan^2 x}{1 + \tan^2 x} = \dfrac{4}{5} \Leftrightarrow \tan^2 x = \dfrac{1}{9}$. Do $0 < \tan x < 1$ nên $\tan x = \dfrac{1}{3}$.

*Nhận xét:* Bạn Nguyễn Hoàng Anh Thư (10 Toán 2, THPT chuyên Quốc học Huế) và bạn Nguyễn Hùng Cường (Bình Định) đã phát hiện đúng sai lầm và đưa ra lời giải như ở cách 1. — **KIHIVI**

## Đáp án nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-dap-an-nao.webp' | relative_url }}" alt="Chuyên mục Đáp án nào?">
</figure>

Trong giờ bài tập tại lớp 12 Văn, thầy giáo có nêu bài toán sau:

*Cho hàm số $y = \dfrac{x - 2}{x^2 - 2x + m}$. Có bao nhiêu giá trị $m$ để đồ thị hàm số có đúng một tiệm cận đứng?*
- **A.** $1$
- **B.** $2$
- **C.** $3$
- **D.** $0$

Sau vài phút suy nghĩ, bạn *Cẩm Tú* xung phong lên bảng giải:

> **Lời giải:** Ta biết, $x = x_0$ là một tiệm cận đứng của đồ thị hàm số $y = \dfrac{x - 2}{x^2 - 2x + m}$ khi $\lim\limits_{x \to x_0^+} \dfrac{x - 2}{x^2 - 2x + m} = \pm\infty$ hoặc $\lim\limits_{x \to x_0^-} \dfrac{x - 2}{x^2 - 2x + m} = \pm\infty \Rightarrow x_0$ là một nghiệm của phương trình $x^2 - 2x + m = 0$ (1). Do đó, đồ thị hàm số có đúng một tiệm cận đứng khi PT(1) có đúng một nghiệm, điều này tương đương với PT(1) có nghiệm kép $\Leftrightarrow \Delta' = 1 - m = 0 \Leftrightarrow m = 1$. Với $m = 1$ ta có $y = \dfrac{x - 2}{x^2 - 2x + 1}$ và $\lim\limits_{x \to 1} \dfrac{x - 2}{x^2 - 2x + 1} = -\infty \Rightarrow x = 1$ là tiệm cận đứng duy nhất. Vậy $m = 1$ thỏa mãn. Chọn đáp án **A**.

Sau khi giải xong, cả lớp đều đồng ý với lời giải của bạn *Cẩm Tú*. **Ý kiến của bạn thế nào?**

— **Nguyễn Anh Vũ** *(GV THPT chuyên Chu Văn An, Bình Định)*
