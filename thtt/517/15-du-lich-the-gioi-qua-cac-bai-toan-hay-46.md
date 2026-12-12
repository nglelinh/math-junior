---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 46 & Đề bài toán 48"
slug: "15-du-lich-the-gioi-qua-cac-bai-toan-hay-46"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu (Hà Nội)"
issue: 517
month: 7
year: 2020
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/517/15-du-lich-the-gioi-qua-cac-bai-toan-hay-46/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 46 ($\pi$ in the sky, issue 15, 2011)

**Bài toán 46.** *Tìm tất cả các đa thức $P(x)$ với hệ số thực sao cho $\sin P(x) = P(\sin x),\; x \in \mathbb{R}$.*

**Lời giải.** Trước tiên ta chú ý rằng $P(x) = 0$ và $P(x) = \pm x$ là các nghiệm của bài toán. Ta sẽ chứng minh ngoài các nghiệm đó bài toán không còn nghiệm nào khác.

Nếu $P(x) = ax + b\; (a \neq 0)$ là một nghiệm của bài toán thì $\sin(ax + b) = a\sin x + b,\; x \in \mathbb{R}$. Nếu ta lấy $x = 0,\; x = \pi$ và sau đó $x = \frac{\pi}{2}$ thì ta suy ra $a = \pm 1,\; b = 0$, do đó có $2$ nghiệm trong các nghiệm kể trên.

Giả sử rằng đa thức $P(x)$ là đa thức có bậc nhỏ nhất là $2$ và là nghiệm. Ta sẽ đưa ra hai lập luận chứng tỏ giả sử này là không thể xảy ra.

- **Lập luận thứ nhất:** Do $P(x)$ là đa thức nên nó chỉ có hữu hạn nghiệm trong khoảng $[-1; 1]$, giả sử có $n$ nghiệm trong khoảng đóng này. Khi đó trong khoảng tùy ý $[s; s + 1]$, $P(\sin x)$ có nhiều nhất $2n$ nghiệm vì trên khoảng có độ dài $1$, $\sin x$ có thể lấy mỗi giá trị nhiều nhất hai lần.
  Mặt khác, $P(x)$ có bậc nhỏ nhất là $2$ nên ta có $|P'(x)| \to \infty$ khi $x \to \pm\infty$ (đạo hàm $P'(x)$ có bậc nhỏ nhất là $1$). Đặc biệt có một khoảng $[s; s + 1]$ trên đó $|P'(x)| > (2n + 1)\pi$.
  Theo định lý giá trị trung bình, $|P(s + 1) - P(s)| > (2n + 1)\pi$. Vì vậy khoảng giữa $P(s)$ và $P(s + 1)$ chứa ít nhất $2n + 1$ bội của $\pi$. Theo định lý giá trị trung gian, $P(x)$ lấy ít nhất $2n + 1$ giá trị là bội của $\pi$ trên khoảng $[s; s + 1]$, điều này khẳng định rằng $\sin P(x)$ có ít nhất $2n + 1$ nghiệm trên khoảng này.
  Từ $P(\sin x)$ và $\sin P(x)$ có số nghiệm khác nhau trên khoảng $[s; s + 1]$, chúng không thể bằng nhau.

- **Lập luận thứ hai:** Vẫn giả sử $P(x)$ có bậc nhỏ nhất là $2$. Ta phải có:
  $$\sin(P(x + 2\pi)) = P(\sin(x + 2\pi)) = P(\sin x) = \sin P(x),\quad \forall x \in \mathbb{R}.$$
  Vì vậy với mọi $x$ ta có thể tìm số nguyên $k(x)$ hoặc $h(x)$ sao cho:
  $$P(x + 2\pi) - P(x) = 2k(x)\pi \quad \text{hoặc} \quad P(x + 2\pi) + P(x) = (2h(x) + 1)\pi.$$
  Với mỗi cặp số nguyên $(k; h)$ ta xác định tập hợp:
  $$A_{(k; h)} = \left\{x \in \mathbb{R} : P(x + 2\pi) - P(x) = 2k\pi \text{ hoặc } P(x + 2\pi) + P(x) = (2h + 1)\pi\right\}.$$
  Từ $\mathbb{R} = \bigcup_{(k; h) \in \mathbb{Z} \times \mathbb{Z}} A_{(k; h)}$, ta kết luận rằng có ít nhất một tập hợp $A_{(k; h)}$ là vô hạn, vì nếu trái lại hợp đếm được đó là tập đếm được trong khi $\mathbb{R}$ là không đếm được.
  Nếu $A_{(k; h)}$ có vô hạn phần tử thì ít nhất một trong hai phương trình $P(x + 2\pi) - P(x) = 2k\pi$ hoặc $P(x + 2\pi) + P(x) = (2h + 1)\pi$ có vô hạn nghiệm. Điều này là không thể vì khi đó hoặc đa thức $P(x + 2\pi) - P(x)$ hoặc đa thức $P(x + 2\pi) + P(x)$ là đa thức hằng (mâu thuẫn với $\deg P \ge 2$).

*Nhận xét:* Có ít bạn tham gia giải bài này; lời giải tốt hơn cả là của các bạn Nguyễn Thị Bảo Ngọc (Thừa Thiên Huế) và Lê Thị Mỹ Duyên (Quảng Bình). — *Như Hoàng.*

## Bài tập đề nghị — Bài toán 48

*Bạn đọc hãy gửi lời giải về Tòa soạn trước ngày 31.8.2020.*

**Bài toán 48.** *Chứng minh rằng với mọi số nguyên $n > 6$ thì:*
$$\left(\frac{n}{2}\right)^n > n! > \left(\frac{n}{3}\right)^n.$$
— *Khánh Hữu (Hà Nội).*
