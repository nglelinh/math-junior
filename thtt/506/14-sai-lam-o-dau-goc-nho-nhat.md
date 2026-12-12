---
layout: thtt_article
title: "Sai lầm ở đâu? – Góc nhỏ nhất!"
slug: 14-sai-lam-o-dau-goc-nho-nhat
section: "Sai lầm ở đâu?"
author: "KIHIVI, Nguyễn Anh Vũ"
issue: 506
month: "08"
year: 2019
magazine_pages: "47"
pages: [50]
lang: vi
permalink: /thtt/506/14-sai-lam-o-dau-goc-nho-nhat/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải nào đúng?

*(Đề đăng trên TH&TT số 502, tháng 4 năm 2019)*

**Phân tích sai lầm.** Việc suy ra $z = (|z| - 4) + i|z|$ là phương trình hệ quả của cả hai phương trình ở đề bài. Do đó nếu tìm được ra $z$ thì phải thử lại các điều kiện của bài toán có thỏa mãn hay không. Cả hai lời giải đã quên không thử lại (và nếu thử lại sẽ thấy hệ phương trình trên vô nghiệm nên $|z|$ không tồn tại).

**Lời giải đúng.** Đặt $z = a + ib$ ($a, b \in \mathbb{R}$). Từ điều kiện của bài toán suy ra

$$\begin{cases} 2a = 4 \\ 3a = \sqrt{a^2 + b^2} \\ b = \sqrt{a^2 + b^2}. \end{cases}$$

Từ phương trình thứ nhất suy ra $a = 2$. Từ hai phương trình cuối suy ra $b = 3a = 6$. Tuy nhiên cặp số $(a, b) = (2, 6)$ không thỏa mãn phương trình $b = \sqrt{a^2 + b^2}$. Vậy hệ vô nghiệm, do đó không tồn tại $z$ thỏa mãn bài toán.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm.

*KIHIVI*

## Góc nhỏ nhất!

Trong giờ ôn thi THPTQG tại lớp 12 Anh, thầy giáo có nêu bài toán sau:

*Trong không gian $Oxyz$ cho đường thẳng $d : \begin{cases} x = 1 + t \\ y = -3 - 2t \\ z = 1 - t \end{cases}$ và $\text{mp}(P) : -2x + y + 2z + 2 = 0$. $(Q)$ là mặt phẳng chứa $d$ và tạo với $\text{mp}(P)$ một góc nhỏ nhất. Gọi $\overrightarrow{n_Q} = (a; b; -1)$ là một vectơ pháp tuyến của $(Q)$. Khẳng định nào sau đây đúng:*

- **A.** $a - b = 1$
- **B.** $a \cdot b = 2$
- **C.** $a + b = 2$
- **D.** Không tồn tại $a, b$.

**Lời giải của bạn Trà My:**

Ta có VTPT của $(P)$ là $\overrightarrow{n_P} = (-2; 1; 2)$ và VTCP của $d$ là $\vec{u} = (1; -2; -1)$. Ta có $d \subset (Q) \Rightarrow \vec{u} \perp \overrightarrow{n_Q} \Leftrightarrow \vec{u}\cdot\overrightarrow{n_Q} = 0 \Leftrightarrow a - 2b + 1 = 0 \Leftrightarrow a = 2b - 1$. Gọi $\varphi$ là góc giữa $(P)$ và $(Q)$, ta có:

$$\cos\varphi = \left|\cos(\overrightarrow{n_P}, \overrightarrow{n_Q})\right| = \frac{|-2a + b - 2|}{3\sqrt{a^2 + b^2 + (-1)^2}} = \frac{|b|}{\sqrt{5b^2 - 4b + 2}}.$$

Ta có $0 \le \varphi \le \dfrac{\pi}{2} \Rightarrow$ giá trị nhỏ nhất của $\varphi$ là $0 \Rightarrow \cos\varphi = 1 \Leftrightarrow \dfrac{|b|}{\sqrt{5b^2 - 4b + 2}} = 1 \Leftrightarrow 4b^2 - 4b + 2 = 0$, phương trình này vô nghiệm nên không tồn tại $a, b$. Chọn **D**.

**Lời giải của bạn Bân Bân:**

Ta có VTPT của $(P)$ là $\overrightarrow{n_P} = (-2; 1; 2)$ và VTCP của $d$ là $\vec{u} = (1; -2; -1)$. Gọi $\varphi$ là góc giữa $(P)$ và $(Q)$, ta có $0^\circ \le \varphi \le 90^\circ \Rightarrow$ giá trị nhỏ nhất của $\varphi$ là $0^\circ$. Mà $\varphi = 0^\circ \Leftrightarrow (Q) \equiv (P)$ hoặc $(Q) \parallel (P)$, điều này không xảy ra vì $\vec{u}, \overrightarrow{n_P}$ không vuông góc với nhau nên $d$ cắt $(P)$ tại một điểm; ta lại có $d \subset (Q)$ nên $(Q)$ không song song và không trùng với $(P)$. Vậy không tồn tại $\text{mp}(Q)$, nên không tồn tại $a, b$. Chọn đáp án **D**.

Lúc đầu chỉ có Trà My giải và chọn D, bây giờ có thêm Bân Bân giải và cũng chọn D, cả lớp 12 Anh tin đáp án là D. *Còn lời giải của bạn thì thế nào?*

*NGUYỄN ANH VŨ (GV THPT chuyên Chu Văn An, Hoài Nhơn, Bình Định)*
