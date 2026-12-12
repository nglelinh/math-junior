---
layout: thtt_article
title: "Định lý Chvátal về phòng trưng bày nghệ thuật"
slug: "09-dinh-ly-chvatal-ve-phong-trung-bay-nghe-thuat"
section: "Bạn có biết"
author: "Hoàng Đức Tân sưu tầm và biên soạn (Hà Nội)"
issue: 537
month: 3
year: 2022
magazine_pages: "34–38"
pages: "34–38"
lang: vi
permalink: /thtt/537/09-dinh-ly-chvatal-ve-phong-trung-bay-nghe-thuat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết">
</figure>

## 1. Mở đầu

Việc phân bố các vệ sĩ để bảo vệ một Phòng trưng bày nghệ thuật luôn được các chủ sở hữu quan tâm. Mặt bằng của phòng trưng bày có thể mô hình hóa bằng một **đa giác đơn** $P$: một dãy có thứ tự gồm các đỉnh $p_1, \dots, p_n\ (n \ge 3)$ cùng các cạnh nối $p_i$ với $p_{i+1}$ ($p_{n+1} \equiv p_1$) sao cho không có hai cạnh không liên tiếp nào cắt nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-1.svg' | relative_url }}" alt="Hình 1. Ví dụ hai đa giác đơn">
  <figcaption>Hình 1. Ví dụ hai đa giác đơn.</figcaption>
</figure>

Tháng 8/1976 tại hội nghị ở Stanford, nhà toán học Victor Klee đặt câu hỏi: *Số lượng vệ sĩ tối thiểu cần để quan sát toàn bộ phòng trưng bày nghệ thuật là bao nhiêu?* (Mỗi vệ sĩ là một điểm có góc nhìn $360^\circ$, quan sát được một điểm nếu đoạn nối hai điểm nằm hoàn toàn trong đa giác). Ít ngày sau, Václav Chvátal chứng minh được kết quả:

**Định lý Chvátal về Phòng trưng bày Nghệ thuật.** *Chỉ cần nhiều nhất là $\left[\dfrac{n}{3}\right]$ vệ sĩ để canh gác một phòng trưng bày nghệ thuật có $n$ cạnh (với $[x]$ là số nguyên lớn nhất không vượt quá $x$).*

Để thấy $\left[\dfrac{n}{3}\right]$ là cận trên chặt nhất, xét phòng trưng bày hình chiếc lược gồm $k$ răng và $3k$ cạnh (Hình 2): cần đúng $k$ vệ sĩ, mỗi vệ sĩ phụ trách quan sát một răng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-2.svg' | relative_url }}" alt="Hình 2. Phòng trưng bày hình chiếc lược có 3k cạnh và k răng">
  <figcaption>Hình 2. Phòng trưng bày nghệ thuật hình chiếc lược có $3k$ cạnh và $k$ răng ($k = 5$).</figcaption>
</figure>

## 2. Chứng minh Định lý Chvátal

Năm 1978, Steve Fisk công bố một chứng minh ngắn gọn tuyệt đẹp (được chọn vào cuốn *Proofs from THE BOOK* của M. Aigner và G. M. Ziegler), gồm 3 bước:

### a) Luôn có thể phân hoạch tam giác một đa giác đơn

Ta chia đa giác thành các tam giác bằng các đường chéo nằm hoàn toàn bên trong đa giác. Để thấy luôn tồn tại một đường chéo như vậy, đặt đèn pin tại một đỉnh $X$ chiếu dọc cạnh tới đỉnh kề $Y$, rồi quay tia sáng vào trong đa giác cho tới khi gặp đỉnh đầu tiên $Z$. Trong $\triangle XYZ$ không chứa đỉnh nào khác của đa giác, nên đoạn $XZ$ (hoặc $YZ$) là đường chéo bên trong chia đa giác thành hai đa giác nhỏ hơn. Lặp lại quá trình này sẽ thu được một phân hoạch tam giác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-3.svg' | relative_url }}" alt="Hình 3. Quá trình tìm đường chéo XZ">
  <figcaption>Hình 3. Minh họa quá trình tìm đường chéo $XZ$ chia đa giác đơn thành hai đa giác nhỏ hơn.</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-4.svg' | relative_url }}" alt="Hình 4. Phân hoạch tam giác một đa giác đơn">
  <figcaption>Hình 4. Phân hoạch tam giác một đa giác đơn.</figcaption>
</figure>

### b) Mọi phân hoạch tam giác của đa giác đơn đều tô đẹp được bằng 3 màu

Tô 3 đỉnh của một tam giác bất kỳ bằng 3 màu khác nhau ($1, 2, 3$). Với mỗi tam giác kề chung cạnh, hai đỉnh trên cạnh chung đã có 2 màu khác nhau nên đỉnh còn lại được tô duy nhất bằng màu thứ ba. Lặp lại cho mọi tam giác sẽ tô đẹp được toàn bộ $n$ đỉnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-5.svg' | relative_url }}" alt="Hình 5. Tô màu các đỉnh bằng 3 màu 1, 2, 3">
  <figcaption>Hình 5. Tô màu các đỉnh của phân hoạch tam giác bằng ba màu $1, 2, 3$.</figcaption>
</figure>

### c) Đặt vệ sĩ tại các đỉnh có màu xuất hiện ít nhất

Giả sử màu xuất hiện ít nhất có $k$ đỉnh. Vì có $n$ đỉnh được tô bằng $3$ màu nên $k \le \left[\dfrac{n}{3}\right]$. Đặt $k$ vệ sĩ tại $k$ đỉnh mang màu này: do mỗi tam giác nhỏ đều chứa đúng một đỉnh mang màu đó, toàn bộ phòng trưng bày được quan sát trọn vẹn.

## 3. Những vấn đề khác về Phòng trưng bày nghệ thuật

### 3.1. Phòng trưng bày nghệ thuật trực giao

Nếu mọi cặp cạnh kề nhau đều vuông góc, ta có đa giác trực giao. Hình chiếc lược trực giao $k$ răng có $4k$ cạnh (Hình 6) cho thấy cận dưới là $\left[\dfrac{n}{4}\right]$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-6.svg' | relative_url }}" alt="Hình 6. Phòng trưng bày trực giao hình chiếc lược">
  <figcaption>Hình 6. Phòng trưng bày nghệ thuật trực giao hình chiếc lược với $k$ răng và $4k$ cạnh ($k = 4$).</figcaption>
</figure>

**Định lý Phòng trưng bày nghệ thuật trực giao.** *Chỉ cần nhiều nhất là $\left[\dfrac{n}{4}\right]$ vệ sĩ để bảo vệ một phòng trưng bày nghệ thuật trực giao có $n$ cạnh.* (Chứng minh bằng cách phân hoạch thành các tứ giác lồi và tô đẹp $4$ màu.)

### 3.2. Vệ sĩ cơ động

- **Định lý Phòng trưng bày cho Vệ sĩ cơ động:** Nếu mỗi vệ sĩ tuần tra dọc một đoạn tuyến bên trong phòng thì cần nhiều nhất $\left[\dfrac{n}{4}\right]$ vệ sĩ cơ động.
- **Phỏng đoán cho vệ sĩ cạnh:** Nếu vệ sĩ chỉ tuần tra dọc một cạnh của đa giác thì cần nhiều nhất $\left[\dfrac{n}{4}\right]$ vệ sĩ cạnh (ngoại trừ một số trường hợp đặc biệt).

### 3.3. Phòng trưng bày nghệ thuật ba chiều

Trong không gian 3 chiều, việc phân hoạch tứ diện không phải lúc nào cũng thực hiện được: **Tồn tại các khối đa diện không thể phân hoạch thành các tứ diện chỉ dùng các đỉnh của nó.** Ví dụ đơn giản nhất là **đa diện Schönhardt** (1928): xuất phát từ lăng trụ tam giác đều $ABC.A'B'C'$ thêm các đường chéo $AB', BC', CA'$ rồi xoay mặt đáy trên một góc nhỏ (chẳng hạn $30^\circ$) sao cho các mặt bên gập vào trong tạo thành đa diện không lồi (Hình 7).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-7.svg' | relative_url }}" alt="Hình 7. Xây dựng đa diện Schönhardt">
  <figcaption>Hình 7. Cách xây dựng đa diện Schönhardt từ lăng trụ tam giác đều.</figcaption>
</figure>

Hơn nữa, trong không gian 3 chiều thậm chí tồn tại khối đa diện mà dù đặt vệ sĩ ở **tất cả** các đỉnh vẫn có những điểm bên trong không thể nhìn thấy (Hình 8).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/fig-09-8.webp' | relative_url }}" alt="Hình 8. Khối đa diện có điểm bên trong không nhìn thấy từ bất kỳ đỉnh nào">
  <figcaption>Hình 8. Một ví dụ về khối đa diện với các điểm bên trong không nhìn thấy được từ bất kỳ đỉnh nào.</figcaption>
</figure>

## 4. Chiếu sáng một căn phòng

Năm 1969, Victor Klee đặt câu hỏi: trong một căn phòng đa giác đơn có tường là gương (tia sáng phản xạ theo quy tắc góc tới bằng góc phản xạ, hấp thụ nếu gặp đúng đỉnh), liệu một nguồn sáng điểm có luôn chiếu sáng được toàn bộ căn phòng? Năm 1995, George Tokarsky chỉ ra một đa giác $26$ cạnh (Hình 9) mà nguồn sáng đặt tại $A$ không thể chiếu tới $B$. Tuy nhiên câu hỏi tổng quát — *liệu có tồn tại căn phòng đa giác đơn không thể chiếu sáng toàn bộ từ bất kỳ điểm nào không?* — vẫn là một bài toán mở.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-9.svg' | relative_url }}" alt="Hình 9. Đa giác 26 cạnh của Tokarsky">
  <figcaption>Hình 9. Căn phòng đa giác $26$ cạnh của George Tokarsky (1995).</figcaption>
</figure>

Nếu cho phép tường cong (ghép từ hai nửa elip đồng dạng có các tiêu điểm $F$, Hình 10 — phòng Penrose), mọi tia sáng đi qua vùng $X$ không bao giờ đi vào vùng $Y$ và ngược lại, nên không điểm nào chiếu sáng được toàn bộ phòng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-09-10.svg' | relative_url }}" alt="Hình 10. Căn phòng tường cong không thể chiếu sáng hoàn toàn">
  <figcaption>Hình 10. Căn phòng tường cong tạo bởi các cung elip có tiêu điểm $F$.</figcaption>
</figure>

## 5. Các vấn đề lý thú dành cho bạn đọc

1. Xét căn phòng hình vuông có tường là gương (đỉnh không phản xạ). Chứng minh không thể chiếu một tia sáng từ một góc để nó quay về đúng góc ấy.
2. Chứng minh cần nhiều nhất $\left[\dfrac{n + 1}{3}\right]$ vệ sĩ để bảo vệ phòng trưng bày có $n$ cạnh và một lỗ đa giác (tổng số cạnh kể cả lỗ là $n$).
3. Chứng minh mọi đa giác trực giao đều phân hoạch được thành các tứ giác lồi có đỉnh là đỉnh của đa giác ban đầu.
4. *(Chưa giải quyết)* Số vệ sĩ "lười biếng" tối thiểu (chỉ nhìn được một nửa mặt phẳng $180^\circ$ phía trước) cho đa giác $n$ cạnh là bao nhiêu?
5. *(Chưa giải quyết)* Có thể bẫy ánh sáng từ một nguồn điểm trong mặt phẳng bằng hữu hạn đoạn thẳng gương rời rạc hay không?

## Tài liệu tham khảo

1. S. Fisk, *A Short Proof of Chvátal's Watchman Theorem*, J. Combin. Theory B 24 (1978), 374.
2. V. Klee, *Is Every Polygonal Region Illuminable from Some Point?*, Amer. Math. Monthly 76 (1969), 180.
3. J. O'Rourke, *Art Gallery Theorems and Algorithms* (Oxford University Press, New York, 1987).
4. G. W. Tokarsky, *Polygonal Rooms Not Illuminable from Every Point*, Amer. Math. Monthly 102 (1995), 867–879.
5. E. Schönhardt, *Über die Zerlegung von Dreieckspolyedern in Tetraeder* (1928).
