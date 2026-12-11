---
layout: thtt_article
title: "Tập hợp mờ"
slug: "12-tap-hop-mo"
section: "Giới thiệu về toán học cao cấp"
author: "Nguyễn Hải Thanh (GV trường ĐH Nông nghiệp Hà Nội)"
issue: 282
month: "12"
year: 2000
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/282/12-tap-hop-mo/
---

## 1. Tại sao lại có tập hợp mờ

Ta đã biết khái niệm tập hợp (cổ điển) như được trình bày ở chương trình Đại số lớp 6 và lớp 10. Gọi $X$ là tập hợp cả các phần tử đang xét. Để chỉ phần tử $x$ của $X$ thuộc vào tập hợp $A$, ta viết $x \in A$ và viết $x \notin A$, nếu $x$ không là một phần tử thuộc $A$.

**Ví dụ 1.** Xét tập hợp $A$ các em học sinh lớp 10 của một trường PTTH. Với mỗi em học sinh $x$ của trường, chỉ có thể xảy ra $x \in A$ hoặc $x \notin A$. Nhưng trong thực tiễn nhiều khi khái niệm *thuộc* hay *không thuộc* chưa thể thấy rõ, chẳng hạn như trong trường hợp sau.

**Ví dụ 2.** Xét tập hợp $\tilde{A}$ các em học sinh ngoan của trường. Lúc này, đối với mỗi em học sinh $x$ của trường, việc xác định $x \in \tilde{A}$ hay $x \notin \tilde{A}$ không còn là việc hiển nhiên. Đó là vì khái niệm "ngoan" ở đây không thể hiểu một cách chính xác tuyệt đối. Hơn nữa, nói một cách khái quát, đối với mỗi em học sinh, tính chất "ngoan" không phải là luôn chắc chắn, xác định, và khó mà mô tả chính xác được. Ngoài ra, để mô tả độ "ngoan" cần có nhiều dữ liệu chi tiết, đôi khi vượt quá khả năng hiện tại cho phép.

Trong thực tế, cũng còn nhiều ví dụ tương tự như thế: tập hợp các em học sinh yêu thích toán của trường, tập hợp các phân số gần đúng của số thực $\pi$, tập hợp các phương án sản xuất đáp ứng được nhu cầu của thị trường. Những tập hợp như vậy có thể được mô tả có hiệu quả hơn bởi *tập hợp mờ*, hay "tập mờ", nếu nói một cách vắn tắt. Ở đó, không có một sự phân tách rõ ràng: "thuộc" hay "không thuộc".

## 2. Tập hợp mờ là gì?

Năm 1965, nhà toán học Mĩ L.A. Zadeh lần đầu tiên đưa ra khái niệm tập mờ. Quay lại ví dụ 2, ta thấy rằng có thể gán cho mỗi học sinh $x$ của trường một độ ngoan nhất định, kí hiệu là $\mu_{\tilde{A}}(x)$ với $0 \le \mu_{\tilde{A}}(x) \le 1$. Khi $\mu_{\tilde{A}}(x) = 1$, ta nói học sinh $x$ hoàn toàn ngoan. Còn khi $\mu_{\tilde{A}}(x) = 0$, ta nói $x$ hoàn toàn không ngoan. Một hàm số $\mu_{\tilde{A}}: X \to [0, 1]$ được định nghĩa như vậy, được gọi là *hàm hội viên* (membership function), hay vắn tắt hơn là *hàm thuộc* của $\tilde{A}$. Sau khi xác định hàm thuộc $\mu_{\tilde{A}}$, tập hợp $\tilde{A}$ các em học sinh ngoan của trường sẽ trở thành một tập mờ.

Một cách tổng quát, một tập mờ $\tilde{A}$ là tập hợp tất cả các cặp $\tilde{A} = \{(x, \mu_{\tilde{A}}(x)) \mid x \in X\}$, trong đó $\mu_{\tilde{A}}: X \to [0, 1]$ là hàm thuộc của $\tilde{A}$. Các cặp $(x, \mu_{\tilde{A}}(x))$ với $\mu_{\tilde{A}}(x) = 0$, thường được bỏ qua mà không cần liệt kê hay mô tả.

Rõ ràng rằng, việc xác định và gán cho mỗi học sinh $x$ của trường một độ ngoan $\mu_{\tilde{A}}(x)$ không phải là dễ dàng. Điều này phải được tiến hành dựa vào dữ liệu chi tiết về quản lí học sinh, vào các đánh giá chủ quan của thầy, cô giáo v.v... Dù sao, với khái niệm tập mờ, việc phân loại học sinh (ngoan hay không ngoan) của trường cũng trở thành linh hoạt và sát với thực tế hơn.

Cho tập mờ $\tilde{A}$. Với mỗi số thực $\alpha \in [0; 1]$, ta có thể định nghĩa *tập mức* $\tilde{A}_\alpha$ của $\tilde{A}$ như sau:
$$\tilde{A}_\alpha = \{x \mid \mu_{\tilde{A}}(x) \ge \alpha\}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/figures/fig-tap-mo-hinh1.svg' | relative_url }}" alt="Hình 1 — Các tập mức của tập mờ">
  <figcaption>Hình 1</figcaption>
</figure>

Trên hình 1, ta minh họa các tập mức $\tilde{A}_0; \tilde{A}_{0,4}; \tilde{A}_{0,8}; \tilde{A}_1$ của $\tilde{A}$. Dễ thấy, các tập mức là những tập hợp cổ điển thông thường, và $\tilde{A}_1 \subset \tilde{A}_{0,8} \subset \tilde{A}_{0,4} \subset \tilde{A}_0$.

Nếu hàm thuộc $\mu_{\tilde{A}}$ chỉ nhận một trong hai giá trị $0$ hoặc $1$, thì $\tilde{A}$ trở thành một tập hợp theo nghĩa thông thường, và nó chỉ có hai tập mức $\tilde{A}_0$ và $\tilde{A}_1$. Trên hình 1, độ đậm, mô tả mức độ thuộc của $x \in X$ vào tập mờ $\tilde{A}$, mờ dần từ trong ra ngoài, từ $\tilde{A}_1$ tới $\tilde{A}_0$.

**Ví dụ 3.** Một tập mờ $\tilde{A}$ các số thực gần bằng $10$ được định nghĩa bởi hàm thuộc $\mu_{\tilde{A}}(x) = (1 + (x - 10)^2)^{-1}$, có đồ thị cho trên hình 2. Một tập mờ $\tilde{B}$ các số nguyên gần bằng $10$ có thể được cho bởi cách liệt kê như sau:
$$\tilde{B} = \{(7; 0{,}1),\; (13; 0{,}1),\; (8; 0{,}5),\; (12; 0{,}5),\; (9; 0{,}8),\; (11; 0{,}8),\; (10; 1)\}.$$
Sự liệt kê này xác định hàm $\mu_{\tilde{B}}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/282/figures/fig-tap-mo-hinh2.svg' | relative_url }}" alt="Hình 2 — Đồ thị hàm thuộc của tập mờ các số thực gần bằng 10">
  <figcaption>Hình 2</figcaption>
</figure>

## 3. Các phép toán trên các tập mờ

Cho hai tập mờ $\tilde{A}$ và $\tilde{B}$. Lúc đó các phép toán cơ bản trên $\tilde{A}$ và $\tilde{B}$ có thể được định nghĩa như sau:

- i) Giao $\tilde{C}$ của $\tilde{A}$ và $\tilde{B}$ là $\tilde{C} = \tilde{A} \cap \tilde{B}$ với $\mu_{\tilde{C}}(x) = \min\{\mu_{\tilde{A}}(x), \mu_{\tilde{B}}(x)\}\ \forall x$.
- ii) Hợp $\tilde{D}$ của $\tilde{A}$ và $\tilde{B}$ là $\tilde{D} = \tilde{A} \cup \tilde{B}$ với $\mu_{\tilde{D}}(x) = \max\{\mu_{\tilde{A}}(x), \mu_{\tilde{B}}(x)\}\ \forall x$.
- iii) Phần bù $C_{\tilde{A}}$ của $\tilde{A}$ có hàm thuộc là $\mu_{C_{\tilde{A}}}(x) = 1 - \mu_{\tilde{A}}(x)\ \forall x$.

**Câu hỏi 1.** Cho $\tilde{A} = \{(3; 0{,}2),\; (4; 0{,}4),\; (5; 0{,}6),\; (7; 1),\; (8; 1)\}$ và $\tilde{B} = \{(1; 0{,}2),\; (2; 0{,}5),\; (3; 0{,}8),\; (5; 0{,}7),\; (6; 0{,}3)\}$. Hãy xác định $\tilde{A} \cap \tilde{B}$, $\tilde{A} \cup \tilde{B}$. Chứng tỏ rằng $\tilde{A} \cap C_{\tilde{A}}$ không phải là tập hợp rỗng (theo nghĩa thông thường).

**Câu hỏi 2.** Hai tập mờ $\tilde{A}$ và $\tilde{B}$ được coi là đồng nhất, nếu $\mu_{\tilde{A}}(x) \equiv \mu_{\tilde{B}}(x)\ \forall x$. Hãy kiểm nghiệm các đẳng thức sau (với các phép toán trên tập mờ đã ở trên):
- i) $\tilde{A} \cap \tilde{B} = \tilde{B} \cap \tilde{A}$, $\tilde{A} \cup \tilde{B} = \tilde{B} \cup \tilde{A}$.
- ii) $(\tilde{A} \cap \tilde{B}) \cap \tilde{C} = \tilde{A} \cap (\tilde{B} \cap \tilde{C})$, $(\tilde{A} \cup \tilde{B}) \cup \tilde{C} = \tilde{A} \cup (\tilde{B} \cup \tilde{C})$.
- iii) $\tilde{A} \cap (\tilde{B} \cup \tilde{C}) = (\tilde{A} \cap \tilde{B}) \cup (\tilde{A} \cap \tilde{C})$, $\tilde{A} \cup (\tilde{B} \cap \tilde{C}) = (\tilde{A} \cup \tilde{B}) \cap (\tilde{A} \cup \tilde{C})$.

## 4. Ứng dụng của Toán học mờ

Việc nghiên cứu tập mờ đã trở thành một lĩnh vực của Toán học và Tin học, gọi là Toán học mờ (Fuzzy Mathematics). Hiện nay, Hội Toán học mờ quốc tế, do nhà toán học người Pháp D. Dubois làm chủ tịch, là một tổ chức rộng lớn bao gồm rất nhiều nước hội viên như Mĩ, Pháp, Trung Quốc, Nhật Bản, Australia v.v... Mỗi nước hội viên cũng có Hội Toán học mờ của mình. Hàng năm, hàng nghìn công trình, bao gồm các chuyên khảo và các bài báo khoa học được công bố trong các lĩnh vực Toán học mờ và ứng dụng, như Tôpô mờ, Độ đo mờ, Thông tin mờ, Lôgic mờ, Ngôn ngữ mờ, Trí tuệ nhân tạo, Lí thuyết khả năng, Vận trù học, Hệ quản trị mờ v.v...

Nhà toán học người Đức H.J. Zimmermann là một trong những người đầu tiên áp dụng lí thuyết tập mờ và hệ thống mờ vào quy hoạch tối ưu và lí thuyết quyết định. Nhà toán học người Nhật Bản M. Sakawa có rất nhiều công trình về các phương pháp đối thoại giữa người ra quyết định và máy tính (interactive methods) để giải các bài toán tối ưu nhiều mục tiêu phi tuyến trong môi trường mờ. Lí thuyết tập mờ và hệ thống mờ cũng được ứng dụng rất hiệu quả vào các lĩnh vực công nghệ, kinh tế, quản lí, môi trường, tin học, y học, công nghiệp, nông nghiệp. Sự "bùng nổ toán học mờ" bắt đầu từ Nhật Bản đang lan rộng khắp thế giới. Có hai nhà toán học người Việt Nam là Nguyễn H.T (ở Canada) và Phạm T.D (ở Australia) đã có những công trình được đánh giá cao trong lĩnh vực này.

Các nhà toán học Việt Nam nghiên cứu Toán học mờ đã thành lập Phân hội Toán học mờ thuộc Hội Toán học VN và bước đầu có một số công trình về suy luận xấp xỉ, ứng dụng Toán học mờ trong y học phương Đông (TS Nguyễn Hoàng Phương, Viện Công nghệ Thông tin), nhận dạng mờ, điều khiển mờ (TS Nguyễn Thanh Thủy, ĐH Bách Khoa Hà Nội), lôgic mờ (TS Bùi Công Cường, Viện Toán học VN), tối ưu mờ (TS Nguyễn Hải Thanh, trường ĐH Nông nghiệp Hà Nội) v.v...
