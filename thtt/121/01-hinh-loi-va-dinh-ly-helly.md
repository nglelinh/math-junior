---
layout: thtt_article
title: "Hình lồi và định lý Helly"
slug: "01-hinh-loi-va-dinh-ly-helly"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Hoàng Đức Tận"
issue: 121
month: "9–10"
year: 1981
magazine_pages: "1–3"
lang: vi
permalink: /thtt/121/01-hinh-loi-va-dinh-ly-helly/
---

Các bạn thân mến!

Có lẽ trong toán học lý thuyết (đặc biệt là hình học tổ hợp) và trong toán ứng dụng (đặc biệt là toán kinh tế) thì hình lồi là một trong các đối tượng có tầm quan trọng đặc biệt, được nhiều người quan tâm đến, do nó có nhiều ứng dụng đặc sắc. Trong bài viết này tôi muốn giới thiệu với bạn đọc một số tính chất lý thú của hình lồi.

Hình $M$ (trên mặt phẳng hay trong không gian) được gọi là **hình lồi**, nếu với mọi cặp điểm $A, B \in M$ thì đoạn thẳng $AB$ nằm hoàn toàn trong $M$ (ta viết là $[AB] \subset M$). Ta quy ước gọi **miền lồi** (bao lồi) của các điểm $A_1, A_2, \dots, A_n$ là hình lồi có diện tích nhỏ nhất chứa các điểm $A_1, \dots, A_n$. Ta có định lý sau đây:

**Định lý.** Trên mặt phẳng (hay trong không gian) cho $k$ điểm $A_1, \dots, A_k$ ($k$ là số tự nhiên nào đó). Khi đó điểm $M$ là thuộc miền lồi của các điểm $A_1, \dots, A_k$ khi và chỉ khi tồn tại các số thực không âm $\lambda_1, \lambda_2, \dots, \lambda_k$ sao cho có:

$$\begin{cases} \lambda_1 + \lambda_2 + \dots + \lambda_k = 1 \\ \overrightarrow{OM} = \lambda_1 \overrightarrow{OA_1} + \dots + \lambda_k \overrightarrow{OA_k} \end{cases} \qquad (*)$$

trong đó $O$ là một điểm bất kỳ trên mặt phẳng (hay trong không gian).

*Chứng minh:* Ta ký hiệu $G$ là miền lồi của các điểm $A_1, \dots, A_k$ và ký hiệu $\widetilde{G}$ là tập tất cả các điểm thỏa mãn các quan hệ $(*)$.

Hiển nhiên ta có $A_1, \dots, A_k \in \widetilde{G}$. Chẳng hạn, từ $1 + 0 + \dots + 0 = 1$ và $\overrightarrow{OA_1} = 1 \cdot \overrightarrow{OA_1} + 0 \cdot \overrightarrow{OA_2} + \dots + 0 \cdot \overrightarrow{OA_k}$ ta suy ra $A_1 \in \widetilde{G}$.

Ta chứng minh $\widetilde{G}$ lồi. Thật vậy, giả sử $M, N$ là các điểm bất kỳ của $\widetilde{G}$. Khi đó tồn tại các số thực không âm $\lambda_1, \dots, \lambda_k$ và $\mu_1, \dots, \mu_k$ thỏa mãn các quan hệ:

$$\lambda_1 + \dots + \lambda_k = 1, \quad \overrightarrow{OM} = \lambda_1 \overrightarrow{OA_1} + \dots + \lambda_k \overrightarrow{OA_k};$$

$$\mu_1 + \dots + \mu_k = 1, \quad \overrightarrow{ON} = \mu_1 \overrightarrow{OA_1} + \dots + \mu_k \overrightarrow{OA_k}.$$

Nếu mọi điểm $P$ thuộc đoạn $MN$ thì ta sẽ có:

$$\overrightarrow{OP} = \overrightarrow{OM} + \overrightarrow{MP} = \overrightarrow{OM} + \nu \overrightarrow{MN} \qquad (\text{xem hình 1}),$$

ở đây $\nu$ là số thực thỏa mãn $0 \le \nu \le 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1 — Điểm P thuộc đoạn thẳng MN">
  <figcaption>Hình 1</figcaption>
</figure>

Do đó:

$$\begin{aligned}
\overrightarrow{OP} &= \overrightarrow{OM} + \nu(\overrightarrow{ON} - \overrightarrow{OM}) = \nu \overrightarrow{ON} + (1 - \nu)\overrightarrow{OM} \\
&= \nu \left(\sum_{i=1}^{k} \mu_i \overrightarrow{OA_i}\right) + (1 - \nu) \left(\sum_{j=1}^{k} \lambda_j \overrightarrow{OA_j}\right) \\
&= \sum_{i=1}^{k} \bigl(\nu \mu_i + (1 - \nu)\lambda_i\bigr) \overrightarrow{OA_i}.
\end{aligned}$$

Vậy $\overrightarrow{OP} = \sum_{i=1}^{k} \rho_i \overrightarrow{OA_i}$, ở đây $\rho_i$ xác định bởi $\rho_i = \nu \mu_i + (1 - \nu)\lambda_i$.

Vì $\nu \ge 0$, $1 - \nu \ge 0$ và mọi $\lambda_i, \mu_i \ge 0$ nên $\rho_i \ge 0$. Ngoài ra:

$$\sum_{i=1}^{k} \rho_i = \nu \sum_{i=1}^{k} \mu_i + (1 - \nu) \sum_{i=1}^{k} \lambda_i = \nu \cdot 1 + (1 - \nu) \cdot 1 = 1.$$

Điều đó chứng tỏ rằng điểm $P$ thỏa mãn quan hệ $(*)$, tức là $P \in \widetilde{G}$. Nói một cách khác là tập $\widetilde{G}$ chứa toàn bộ đoạn thẳng $MN$. Do đó $\widetilde{G}$ là lồi.

Vì $\widetilde{G}$ lồi và $A_1, \dots, A_k \in \widetilde{G}$ nên $\widetilde{G}$ chứa miền lồi của các điểm $A_1, \dots, A_k$. Hay là ta đã chứng minh được $G \subset \widetilde{G}$. Để chứng minh định lý (tức là chứng minh $G = \widetilde{G}$), thì ta chỉ còn phải chứng minh $\widetilde{G} \subset G$ là xong. Sau đây ta sẽ chứng minh điều đó bằng quy nạp theo $k$ (số điểm $A_1, \dots, A_k$).

Khi $k = 2$ thì đối với cặp điểm $A_1, A_2$, tập $\widetilde{G}$ — tức là tập tất cả các điểm $M$ mà $\lambda_1 + \lambda_2 = 1$ và $\overrightarrow{OM} = \lambda_1 \overrightarrow{OA_1} + \lambda_2 \overrightarrow{OA_2}$ (với $\lambda_1, \lambda_2 \ge 0$) — chính là đoạn thẳng $A_1 A_2$ và rõ ràng là nó trùng với miền lồi $G$ của $2$ điểm $A_1$ và $A_2$.

Ta giả thiết rằng đối với $k$ điểm $A_1, \dots, A_k$ thì $G = \widetilde{G}$ (thỏa mãn $(*)$). Bây giờ ta chứng minh rằng điều đó cũng đúng cho $(k + 1)$ điểm $A_1, A_2, \dots, A_k, A_{k+1}$.

Giả sử $M \in \widetilde{G}$, tức là tồn tại $\lambda_1, \dots, \lambda_{k+1} \ge 0$ sao cho $\lambda_1 + \dots + \lambda_k + \lambda_{k+1} = 1$ và ta có:

$$\overrightarrow{OM} = \lambda_1 \overrightarrow{OA_1} + \dots + \lambda_k \overrightarrow{OA_k} + \lambda_{k+1} \overrightarrow{OA_{k+1}}.$$

Trong các số thực $\lambda_1, \lambda_2, \dots, \lambda_k, \lambda_{k+1}$ có ít nhất một số khác $0$. Giả sử số đó là $\lambda_1 \ne 0$. Khi đó $\lambda_1 + \dots + \lambda_k > 0$. Ta ký hiệu $\lambda = \lambda_1 + \dots + \lambda_k > 0$. Sau đó ta ký hiệu $N$ là điểm sao cho:

$$\overrightarrow{ON} = \sum_{i=1}^{k} \frac{\lambda_i}{\lambda} \overrightarrow{OA_i}.$$

Vì $\sum_{i=1}^{k} \frac{\lambda_i}{\lambda} = 1$, nên theo giả thiết quy nạp ta có $N$ phải thuộc miền lồi của các điểm $A_1, \dots, A_k$ (hình 2), và rõ ràng $N$ cũng phải nằm trong miền lồi của các điểm $A_1, A_2, \dots, A_k, A_{k+1}$. Ta cũng có $\lambda + \lambda_{k+1} = 1$ và có hệ thức:

$$\overrightarrow{OM} = \sum_{j=1}^{k+1} \lambda_j \overrightarrow{OA_j} = \lambda \sum_{i=1}^{k} \frac{\lambda_i}{\lambda} \overrightarrow{OA_i} + \lambda_{k+1} \overrightarrow{OA_{k+1}} = \lambda \overrightarrow{ON} + \lambda_{k+1} \overrightarrow{OA_{k+1}}.$$

Từ đó ta suy ra rằng điểm $M$ phải thuộc đoạn thẳng $N A_{k+1}$ (hình 2). Nhưng vì cả $2$ điểm $N$ và $A_{k+1}$ đều thuộc miền $G$ lồi, cho nên $M$ cũng phải thuộc $G$. Điều đó chứng tỏ rằng với mọi điểm $M$ thuộc $\widetilde{G}$ thì $M$ cũng phải thuộc $G$, tức là $\widetilde{G} \subset G$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/121/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2 — Chứng minh quy nạp cho k+1 điểm">
  <figcaption>Hình 2</figcaption>
</figure>

Định lý được chứng minh xong hoàn toàn.

Định lý trên đây cho ta nhiều kết quả đẹp đẽ trong toán học sơ cấp. Chẳng hạn bạn đọc hãy dựa vào định lý trên để tính khoảng cách giữa tâm các mặt cầu nội, ngoại tiếp của một tứ diện cho trước (theo các cạnh của tứ diện).

Vào năm 1921 Helly đã áp dụng định lý trên để chứng minh một kết quả nổi tiếng và có rất nhiều ứng dụng về sau này trong toán học. Đó là định lý mang tên ông.

## Định lý Helly

**Định lý Helly.** Nếu trong không gian Ơclit $\mathbb{R}^n$ cho trước một số hữu hạn các vật thể lồi mà trong đó mỗi bộ $n + 1$ vật thể trong các vật thể đã cho có chung nhau $1$ điểm, thì khi đó sẽ tồn tại một điểm chung cho tất cả các vật thể lồi đã cho.

*(Ở đây khi $n = 1$ thì $\mathbb{R}^1$ là đường thẳng; khi $n = 2$ thì $\mathbb{R}^2$ là mặt phẳng; còn khi $n = 3$ thì $\mathbb{R}^3$ là không gian $3$ chiều.)*

*Chứng minh:* Sau đây tôi sẽ chứng minh định lý Helly trong trường hợp $n = 3$ (không gian $3$ chiều thông thường mà chúng ta đang học trong trường phổ thông). Trường hợp $n = 2$ (mặt phẳng) thì cách chứng minh cũng hoàn toàn tương tự, không khác gì lắm so với trường hợp $n = 3$.

Trước hết ta hãy giả thiết rằng ta có $5$ vật thể lồi $F_1, F_2, F_3, F_4, F_5$. Ta chọn lấy $1$ điểm chung cho tất cả các hình đang xét trừ vật thể $F_i$ và ta ký hiệu điểm chung đó là $A_i$ (ở đây $i$ có thể bằng $1, 2, 3, 4, 5$). Khi đó ta nhận được $5$ điểm $A_1, A_2, A_3, A_4, A_5$. Xét các vectơ:

$$\overrightarrow{e_1} = \overrightarrow{A_5 A_1}, \quad \overrightarrow{e_2} = \overrightarrow{A_5 A_2}, \quad \overrightarrow{e_3} = \overrightarrow{A_5 A_3}, \quad \overrightarrow{e_4} = \overrightarrow{A_5 A_4}.$$

Bởi vì $4$ vectơ đó nằm trong không gian Ơclit $3$ chiều nên chúng phụ thuộc tuyến tính, tức là tồn tại $4$ số thực $\alpha_1, \alpha_2, \alpha_3, \alpha_4$ không đồng thời bằng $0$ sao cho:

$$\alpha_1 \overrightarrow{e_1} + \alpha_2 \overrightarrow{e_2} + \alpha_3 \overrightarrow{e_3} + \alpha_4 \overrightarrow{e_4} = \vec{0} \qquad (1)$$

*(Đây là $1$ trong các định lý cơ bản của hình giải tích mà các bạn có thể tự kiểm tra lấy được.)*

Bây giờ ta chọn trong không gian một điểm $O$ nào đó và ký hiệu:

$$\vec{r}_1 = \overrightarrow{OA_1}, \quad \vec{r}_2 = \overrightarrow{OA_2}, \quad \vec{r}_3 = \overrightarrow{OA_3}, \quad \vec{r}_4 = \overrightarrow{OA_4}, \quad \vec{r}_5 = \overrightarrow{OA_5}.$$

Khi đó rõ ràng là:

$$\begin{aligned}
\overrightarrow{e_1} &= \overrightarrow{A_5 A_1} = \overrightarrow{OA_1} - \overrightarrow{OA_5} = \vec{r}_1 - \vec{r}_5, \\
&\dots \\
\overrightarrow{e_4} &= \overrightarrow{A_5 A_4} = \overrightarrow{OA_4} - \overrightarrow{OA_5} = \vec{r}_4 - \vec{r}_5.
\end{aligned}$$

Cho nên quan hệ phụ thuộc $(1)$ ta viết trên có thể viết lại dưới dạng sau:

$$\alpha_1(\vec{r}_1 - \vec{r}_5) + \alpha_2(\vec{r}_2 - \vec{r}_5) + \alpha_3(\vec{r}_3 - \vec{r}_5) + \alpha_4(\vec{r}_4 - \vec{r}_5) = \vec{0}$$

Hay:

$$\alpha_1 \vec{r}_1 + \alpha_2 \vec{r}_2 + \alpha_3 \vec{r}_3 + \alpha_4 \vec{r}_4 - (\alpha_1 + \alpha_2 + \alpha_3 + \alpha_4)\vec{r}_5 = \vec{0}.$$

Nói cách khác ta luôn có quan hệ:

$$\alpha_1 \vec{r}_1 + \alpha_2 \vec{r}_2 + \alpha_3 \vec{r}_3 + \alpha_4 \vec{r}_4 + \alpha_5 \vec{r}_5 = \vec{0} \qquad (2)$$

ở đây $\alpha_5 = -(\alpha_1 + \alpha_2 + \alpha_3 + \alpha_4)$, ngoài ra trong các hệ số $\alpha_1, \alpha_2, \alpha_3, \alpha_4, \alpha_5$ có các hệ số khác $0$, và tổng của tất cả $5$ hệ số đó bằng $0$.

Bây giờ ta chuyển trong hệ thức $(2)$ tất cả các phần tử mà có hệ số âm sang vế phải. Giả sử ta xác định được $\alpha_1, \alpha_2, \alpha_3 \ge 0$ còn $\alpha_4, \alpha_5 < 0$, thì ta sẽ nhận được:

$$\alpha_1 \vec{r}_1 + \alpha_2 \vec{r}_2 + \alpha_3 \vec{r}_3 = (-\alpha_4)\vec{r}_4 + (-\alpha_5)\vec{r}_5 \qquad (3)$$

ở đây tất cả các hệ số $\alpha_1, \alpha_2, \alpha_3, (-\alpha_4), (-\alpha_5)$ đều không âm, và $\alpha_1 + \alpha_2 + \alpha_3 = -\alpha_4 - \alpha_5$. Bởi vì ta có số $\gamma = \alpha_1 + \alpha_2 + \alpha_3$ dương nên cả $2$ vế của hệ thức vectơ $(3)$ ta có thể chia cho $\gamma$. Lúc đó ta nhận được:

$$\beta_1 \vec{r}_1 + \beta_2 \vec{r}_2 + \beta_3 \vec{r}_3 = \beta_4 \vec{r}_4 + \beta_5 \vec{r}_5$$

Hay:

$$\beta_1 \overrightarrow{OA_1} + \beta_2 \overrightarrow{OA_2} + \beta_3 \overrightarrow{OA_3} = \beta_4 \overrightarrow{OA_4} + \beta_5 \overrightarrow{OA_5}$$

(ở đây $\beta_1 = \alpha_1/\gamma$, $\beta_2 = \alpha_2/\gamma$, $\beta_3 = \alpha_3/\gamma$, $\beta_4 = -\alpha_4/\gamma$, $\beta_5 = -\alpha_5/\gamma$). Rõ ràng là tất cả các hệ số $\beta_1, \beta_2, \beta_3, \beta_4, \beta_5 \ge 0$ và $\beta_1 + \beta_2 + \beta_3 = \beta_4 + \beta_5 = 1$.

Giả sử $M$ là điểm sao cho:

$$\overrightarrow{OM} = \beta_1 \overrightarrow{OA_1} + \beta_2 \overrightarrow{OA_2} + \beta_3 \overrightarrow{OA_3} = \beta_4 \overrightarrow{OA_4} + \beta_5 \overrightarrow{OA_5}.$$

Khi đó do định lý ta đã chứng minh ở trên, thì ta có điểm $M$ phải nằm trong miền lồi của các điểm $A_1, A_2, A_3$ và ngoài ra nó phải nằm trong miền lồi của các điểm $A_4$ và $A_5$ nữa. Nhưng mỗi một trong các vật thể lồi $F_4, F_5$ lại chứa tất cả các điểm $A_1, A_2, A_3$ và tất nhiên là cả điểm $M$ nữa. Và mỗi một trong các vật thể lồi $F_1, F_2, F_3$ chứa tất cả các điểm $A_4, A_5$ và tất nhiên cả điểm $M$ nữa. Vì vậy tất cả các vật thể $F_1, F_2, F_3, F_4, F_5$ có chứa một điểm chung là $M$.

Tiếp theo ta sẽ kiểm tra bằng quy nạp theo số vật thể đang xét. Giả sử định lý Helly đúng cho $m$ vật thể, ở đây $m \ge 5$. Ta chứng minh nó cũng đúng cho $m + 1$ vật thể $F_1, F_2, \dots, F_{m+1}$. Ký hiệu $\Phi_i = F_i \cap F_{m+1}$ ($i = 1, 2, \dots, m$). Ta nhận được $m$ vật thể lồi $\Phi_1, \dots, \Phi_m$ mà trong đó mỗi một bộ $4$ vật thể là có $1$ điểm chung. Theo giả thiết quy nạp thì $m$ vật thể $\Phi_1, \dots, \Phi_m$ có một điểm chung. Nhưng điều đó có nghĩa là tồn tại $1$ điểm chung của các vật thể $F_1, \dots, F_m, F_{m+1}$. Định lý đã được chứng minh xong.

Các bạn thân mến! Cách chứng minh trên đây rất hay và đẹp. Một điều mà bạn đọc cần lưu ý là định lý Helly có rất nhiều ứng dụng lý thú, có thể trong một vài số báo nữa tôi sẽ giới thiệu một số ứng dụng hay của định lý Helly. Nhân đây chỉ xin nêu một ví dụ là từ định lý trên đây Young đã rút ra một kết quả đặc sắc sau:

**Định lý Young.** Nếu $X$ là một vật thể lồi trong không gian $3$ chiều có đường kính $\le 2$. Khi đó vật thể $X$ sẽ nằm gọn bên trong một hình cầu có bán kính bằng $\frac{\sqrt{6}}{2}$.
