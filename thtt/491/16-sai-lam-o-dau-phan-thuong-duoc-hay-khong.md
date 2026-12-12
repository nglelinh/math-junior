---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Kết quả nào» (Số 487) & Phần thưởng được hay không?"
slug: 16-sai-lam-o-dau-phan-thuong-duoc-hay-khong
section: "Sai lầm ở đâu?"
author: "Kihivi & Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)"
issue: 491
month: "05"
year: 2018
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/491/16-sai-lam-o-dau-phan-thuong-duoc-hay-khong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Kết quả nào *(Đề đăng trên TH&TT số 487, tháng 1 năm 2018)*

**Phân tích.** Tổng của $n$ số hạng đầu trong cấp số cộng có số hạng đầu tiên $u_1$ và công sai $d$ là

$$S_n = \frac{n}{2}(2u_1 + (n - 1)d) = \frac{d}{2}n^2 + \frac{2u_1 - d}{2}n$$

và là đa thức bậc không quá $2$ của biến $n$, có số hạng tự do bằng $0$. Trong khi đề bài cho $S_n = 2n^2 - n + 1$ có số hạng tự do bằng $1$. Chứng tỏ không có cấp số cộng nào thỏa mãn giả thiết của bài toán. Vậy lời giải của cả ba bạn đều sai.

**Lời giải đúng.** Giả sử tồn tại cấp số cộng $(u_n)$ có $S_n = 2n^2 - n + 1, \forall n \in \mathbb{N}^*$. Ta có $u_1 = S_1 = 2$, $u_1 + u_2 = S_2 = 7 \Rightarrow u_2 = 5$, công sai $d = 3$. Dẫn tới $S_n = \dfrac{3}{2}n^2 + \dfrac{1}{2}n$, mâu thuẫn với $S_n = 2n^2 - n + 1$. Vậy tổng $u_{10} + u_{11} + \dots + u_{100}$ không tồn tại. *(Kihivi — Tuyên dương 2 bạn phát hiện đúng sai lầm từ Thừa Thiên Huế và Bến Tre).*

## Phần thưởng được hay không?

Sau khi học xong bài vectơ trong không gian, thầy giáo cho lớp 11A1 một bài tập nâng cao:

**Bài toán.** *Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành và $M$ là trung điểm $SC$. Mặt phẳng $(P)$ chứa $AM$ lần lượt cắt các cạnh $SB, SD$ tại $B', D'$ khác $S$. Khẳng định sau đúng hay sai?*

$$\frac{4}{3} \le \frac{SB'}{SB} + \frac{SD'}{SD} \le \frac{3}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-37-slod-s-abcd.svg' | relative_url }}" alt="Hình chóp S.ABCD và mặt phẳng (AB'MD')">
</figure>

**Lời giải của bạn Phương Thảo.** Đặt $\overrightarrow{SB'} = x\overrightarrow{SB}$, $\overrightarrow{SD'} = y\overrightarrow{SD}$ ($0 < x, y \le 1$). Ta có:

$$\overrightarrow{SD} = \overrightarrow{SA} + \overrightarrow{SC} - \overrightarrow{SB}, \quad \overrightarrow{AM} = -\overrightarrow{SA} + \frac{1}{2}\overrightarrow{SC},$$

$$\overrightarrow{AB'} = -\overrightarrow{SA} + x\overrightarrow{SB}, \quad \overrightarrow{AD'} = (y - 1)\overrightarrow{SA} - y\overrightarrow{SB} + y\overrightarrow{SC}.$$

Do $M \in (P)$ nên tồn tại $m, n$ sao cho $\overrightarrow{AM} = m\overrightarrow{AB'} + n\overrightarrow{AD'}$, đồng nhất hệ số theo $\overrightarrow{SA}, \overrightarrow{SB}, \overrightarrow{SC}$ được $m = \dfrac{1}{2x}$, $n = \dfrac{1}{2y}$ và $-1 = -m + n(y - 1)$, suy ra:

$$\frac{1}{x} + \frac{1}{y} = 3 \Rightarrow y = \frac{x}{3x - 1} \quad \text{với } \frac{1}{3} < x, y \le 1.$$

Do đó $\dfrac{SB'}{SB} + \dfrac{SD'}{SD} = x + y = x + \dfrac{x}{3x - 1} = \dfrac{1}{3}\left(3x - 1 + \dfrac{1}{3x - 1}\right) + \dfrac{2}{3} \ge \dfrac{4}{3}$ (theo BĐT Cauchy).

Khẳng định $\dfrac{SB'}{SB} + \dfrac{SD'}{SD} \le \dfrac{3}{2}$ là sai, vì khi $x = \dfrac{2}{5} > \dfrac{1}{3}$, ta có $\dfrac{SB'}{SB} + \dfrac{SD'}{SD} = \dfrac{12}{5} > \dfrac{3}{2}$.

*Theo bạn, bạn Phương Thảo có được nhận thưởng từ thầy giáo không?* *(Nguyễn Anh Vũ).*
