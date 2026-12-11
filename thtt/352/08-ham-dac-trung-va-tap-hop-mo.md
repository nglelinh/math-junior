---
layout: thtt_article
title: "Hàm đặc trưng và tập hợp mờ"
slug: "08-ham-dac-trung-va-tap-hop-mo"
section: "Giới thiệu về Toán học cao cấp"
author: "Nguyễn Thanh Lâm (GV THPT Chu Văn An, Hà Nội)"
issue: 352
month: "10"
year: 2006
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/352/08-ham-dac-trung-va-tap-hop-mo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/photos/banner-toan-cao-cap.webp' | relative_url }}" alt="Giới thiệu về Toán học cao cấp">
</figure>

> Từ lâu, qua chương trình toán phổ thông, các bạn học sinh đã được làm quen với các khái niệm toán học quan trọng như: tập hợp, ánh xạ, hàm số. Trong phạm vi bài viết này, thông qua khái niệm về tập hợp mờ, chúng tôi muốn đề cập đến một khía cạnh: Người làm toán có thể diễn đạt một tập hợp bằng ánh xạ – hàm số. Những ý tưởng này chẳng những đã làm cho các khái niệm toán học hoàn thiện hơn mà còn làm cho các công cụ toán học sắc bén hơn, toán học gần với cuộc sống hơn.

## A. Tập hợp mờ *(Fuzzy sets)*

Khái niệm *tập hợp mờ* do L. A. Zadeh đề xướng năm 1965. Ý tưởng về tập hợp mờ xuất phát từ khái niệm *hàm đặc trưng* của một tập hợp con $A$ trong một tập hợp $X$ nào đó. Mỗi tập hợp con $A$ được ứng với duy nhất một hàm đặc trưng của nó, kí hiệu là $\chi_A$:

$$\chi_A(x) = \begin{cases} 1 & \text{nếu } x \in A \\ 0 & \text{nếu } x \in X \setminus A. \end{cases}$$

Gọi $\chi_A^{-1}(1)$ là tập hợp các nghịch ảnh của $1$ qua ánh xạ $\chi_A$. Rõ ràng khi đó $A = \chi_A^{-1}(1)$. Điều này gợi ý cho chúng ta đồng nhất một tập hợp $A$ trong $X$ với hàm đặc trưng $\chi_A$ của nó.

Một ví dụ quen biết về hàm đặc trưng là hàm số Dirichlet:

$$D(x) = \begin{cases} 1 & \text{nếu } x \in \mathbb{Q} \\ 0 & \text{nếu } x \in \mathbb{R} \setminus \mathbb{Q}. \end{cases}$$

Rõ ràng hàm $D$ là hàm đặc trưng của tập hợp số hữu tỉ $\mathbb{Q}$ trong tập hợp số thực $\mathbb{R}$. Vậy $\mathbb{Q} = D^{-1}(1)$, ta có thể đồng nhất tập hợp $\mathbb{Q}$ với hàm Dirichlet $D$.

Tổng quát hóa khái niệm này: Với mỗi tập hợp $A \subseteq X$, ta cho ứng với một hàm số $f_A : X \to [0; 1]$, $x \mapsto f_A(x)$ với $f_A(x) \in [0; 1]$. Chỉ có thể xảy ra một trong ba khả năng sau:
1. $f_A(x) = 0$. Điều này tương đương với phần tử $x \notin A$ (nghĩa là $x \in X \setminus A$).
2. $f_A(x) = 1$. Điều này tương đương với phần tử $x \in A$.
3. $0 < f_A(x) < 1$. Ta đặt $f_A(x) = a$, điều này tương đương với việc khẳng định khả năng để phần tử $x \in A$ chỉ với mức độ (xác suất) là $a$.

Suy luận trên cho phép ta đồng nhất một hàm số $f_A : X \to [0; 1]$ với tập hợp $A \subseteq X$, coi $f_A$ là hình ảnh biểu thị tập hợp $A$ và ngược lại: Tập hợp $A$ trong $X$ là một cái bóng của một hàm số $f_A$ từ $X$ đến đoạn $[0; 1]$. Vậy ta đưa ra định nghĩa như sau:

*Cho $X$ là một tập hợp nào đó: Một **tập hợp mờ** trong $X$ là một hàm $A : X \to [0; 1]$.*

(Như vậy theo định nghĩa này, với $A, B \subseteq X$ thì $\chi_A, \chi_B$ cũng là các tập hợp mờ trong $X$).

## B. Các quan hệ và các phép toán trên tập hợp mờ

Bây giờ ta kí hiệu họ tất cả các tập hợp mờ trong $X$ là $F(X)$ và xây dựng các quan hệ và phép toán trên $F(X)$ như sau:

1. Với $A, B \in F(X)$, ta nói rằng $A$ là tập con của $B$ và kí hiệu $A \subseteq B$, nếu $A(x) \le B(x)$ với mọi $x \in X$. Tương tự $A = B$ nếu $A(x) = B(x)$ với mọi $x \in X$.
2. Cho tập hợp mờ $A \in F(X)$. Tập hợp mờ $A' \in F(X)$ được gọi là phần bù của $A$ và kí hiệu $A' = X \setminus A$, nếu $A'(x) = 1 - A(x)$ với mọi $x \in X$.
3. Ta kí hiệu *giá* của tập hợp mờ $A$ bằng $\operatorname{supp} A$ và hiểu như sau: $\operatorname{supp} A = \{x \in X : A(x) > 0\}$. *Một điểm mờ* là một tập hợp mờ mà giá của nó chỉ gồm có một phần tử $x$. Ta nói $\tilde{x}$ là một điểm mờ của tập hợp mờ $A$ và kí hiệu $\tilde{x} \in A$, nếu $\tilde{x}(x) \le A(x)$, với $x$ là giá của $\tilde{x}$.
4. Giao và hợp của hai tập hợp mờ $A$ và $B$ được định nghĩa như sau:

$$(A \cap B)(x) = \min\{A(x), B(x)\} \quad \text{với mọi } x \in X;$$

$$(A \cup B)(x) = \max\{A(x), B(x)\} \quad \text{với mọi } x \in X.$$

Bạn đọc dễ dàng kiểm tra tính hợp lí của các định nghĩa trên. Khi tập hợp mờ được chọn là hàm đặc trưng $\chi_A, \chi_B$:
- $\chi_A \subseteq \chi_B \Leftrightarrow \chi_A(x) \le \chi_B(x), \forall x \in X \Leftrightarrow A \subseteq B$. Tương tự $\chi_A = \chi_B \Leftrightarrow A = B$.
- $(\chi_A \cap \chi_B)(x) = \min\{\chi_A(x), \chi_B(x)\} = 1 \Leftrightarrow x \in A \cap B$, chứng tỏ $\chi_A \cap \chi_B = \chi_{A \cap B}$.
- Tương tự: $(\chi_A \cup \chi_B)(x) = \chi_{A \cup B}(x)$ và $(X \setminus \chi_A)(x) = \chi_{X \setminus A}(x)$.

Tất cả những điều nói trên đưa ta đến kết luận: *Khi tập hợp mờ trong $F(X)$ là hàm đặc trưng $\chi_A$ thì tập hợp $A$ trong $X$ là "cái bóng" khá rõ nét của $\chi_A$.* Khi thay $\chi_A$ bằng một tập hợp mờ $f_A$ tùy ý nhận giá trị cả trong $(0; 1)$, "cái bóng" trở nên mờ dần đi, nhạt dần đi — đó là lí do người ta đặt tên là *tập hợp mờ*.

## C. Vài ứng dụng của tập hợp mờ

Tiếp tục phát triển ý tưởng về tập hợp mờ như thế, năm 1968 C. L. Chang đã đưa ra khái niệm *tôpô mờ* (Fuzzy Topology) $\mathscr{F}$. Không gian tôpô mờ $(X, \mathscr{F})$ của Chang là sự tổng quát của các không gian tôpô $(X, \mathscr{T})$ thông thường bởi lẽ mọi không gian tôpô $(X, \mathscr{T})$ đều có thể xem như một không gian tôpô mờ bằng cách quy định các tập mở mờ là hàm đặc trưng của các tập mở của $(X, \mathscr{T})$.

Đi xa hơn, năm 1994 hai nhà toán học O. Hadzic và Z. Ovcin đã chuyển khái niệm tập hợp mờ sang khái niệm *số mờ* (Fuzzy number) bằng cách thay tập nguồn $X$ của hàm $f_A$ bằng tập hợp số thực $\mathbb{R}$ và cho thêm một số tính chất khác. Dựa vào khái niệm số mờ, hai tác giả trên đã xây dựng thành công *không gian Mêtric mờ* $(X, d, L, \mathbb{R})$, là một sự tổng quát của các không gian Mêtric. Hiện nay, một nhóm chuyên gia của Viện Toán học Việt Nam (trong đó có PGS. TS. Đỗ Hồng Tân) nghiên cứu cách mở rộng *Nguyên lí ánh xạ co* của S. Banach trên cái "nền" không gian mới này và bước đầu đã thu được một số kết quả.
