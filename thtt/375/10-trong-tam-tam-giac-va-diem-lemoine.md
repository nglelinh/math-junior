---
layout: thtt_article
title: "Trọng tâm tam giác và điểm Lemoine"
slug: "10-trong-tam-tam-giac-va-diem-lemoine"
section: "Bạn đọc tìm tòi"
author: "Hoàng Ngọc Cảnh (GV THPT chuyên Hà Tĩnh)"
issue: 375
month: "09"
year: 2008
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/375/10-trong-tam-tam-giac-va-diem-lemoine/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/photos/muc-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Khi nghiên cứu các tính chất của tam giác, ta thấy có một số điểm đóng vai trò đặc biệt và chúng có quan hệ mật thiết với nhau. Thí dụ như:
- Mối liên hệ giữa trọng tâm $G$, trực tâm $H$, tâm đường tròn ngoại tiếp $O$, tâm đường tròn Euler $E$ của một tam giác biểu thị qua hệ thức $\overline{OG} : \overline{GE} : \overline{EH} = 2 : 1 : 3$;
- Khoảng cách $d$ của hai tâm đường tròn ngoại tiếp, nội tiếp và các bán kính của chúng $R, r$ biểu thị qua hệ thức Euler: $d^2 = R^2 - 2rR$.

Sau đây chúng ta sẽ nghiên cứu một mối quan hệ khá đẹp của điểm trọng tâm và điểm Lemoine biểu thị qua mối tương quan về vị trí hình học của chúng trong mỗi một tam giác. Lemoine E. M. (Lơ-Moan, 1840–1912) là nhà toán học Pháp đã nghiên cứu tính chất của điểm Lemoine. Ta đã biết rằng *điểm Lemoine* của một tam giác là điểm nằm trong tam giác sao cho nó là trọng tâm của tam giác có các đỉnh là chân ba đường vuông góc hạ từ điểm đó xuống ba cạnh của tam giác đó (Xem THTT số 150, tháng 4 năm 1986). Trước hết ta hãy nghiên cứu trọng tâm của một tam giác.

Cho tam giác $ABC$; kẻ các trung tuyến $AM, BN, CP$; $G$ là trọng tâm tam giác. Ta có thể coi trung tuyến $AM$ là tập hợp những điểm $X$ nằm trong tam giác sao cho diện tích các tam giác $XAB$ và $XAC$ bằng nhau, hay là tập hợp những điểm $X$ nằm trong tam giác mà các khoảng cách từ $X$ đến hai cạnh $AB, AC$ tỉ lệ nghịch với độ dài của các cạnh đó. Tương tự xét đối với các đường trung tuyến còn lại. $G$ chính là điểm mà khoảng cách từ nó đến ba cạnh tam giác tương ứng tỉ lệ nghịch với độ dài ba cạnh đó.

Liệu có điểm nào nằm trong tam giác mà khoảng cách tới ba cạnh tam giác tương ứng tỉ lệ thuận với độ dài các cạnh đó không? Ta hãy đi tìm câu trả lời. Trước hết lấy đối xứng tia trung tuyến $AM$ qua đường phân giác trong $AD$ của góc $A$ ta được tia $AM_1$ (Hình 1). Suy ra đoạn $AM_1$ là tập hợp những điểm thuộc miền tam giác $ABC$ sao cho khoảng cách từ điểm đó đến hai cạnh $AB$ và $AC$ tỉ lệ thuận với độ dài $AB$ và $AC$. Tương tự, xét đối với các trung tuyến $BN, CP$ có các đoạn $BN_1$ và $CP_1$. Giả sử $AM_1$ cắt $BN_1$ tại điểm $K$. Gọi $H, E, F$ lần lượt là chân của các đường vuông góc hạ từ $K$ xuống các cạnh $BC, AB, AC$ (Hình 2) thì

$$\frac{KF}{AC} = \frac{KE}{AB} = \frac{KH}{BC}. \qquad (1)$$

Rõ ràng $K$ là điểm mà khoảng cách tới ba cạnh tam giác tỉ lệ thuận với độ dài ba cạnh đó, đồng thời dễ thấy $CP_1$ đi qua điểm $K$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/10-hinh-1.svg' | relative_url }}" alt="Hình 1 — Trung tuyến và đường đối trung đồng quy tại G và K">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/10-hinh-2.svg' | relative_url }}" alt="Hình 2 — Hình chiếu H, E, F của điểm Lemoine K xuống ba cạnh">
  <figcaption>Hình 2</figcaption>
</figure>

Theo định lí *Con nhím* (Xem THTT số 170, tháng 6 năm 1989 hoặc *Tuyển chọn theo chuyên đề Toán học và Tuổi trẻ Quyển 3*, trang 173, NXBGD 2008) và hệ thức $(1)$ ta có:

$$\overrightarrow{KH} + \overrightarrow{KE} + \overrightarrow{KF} = \vec{0}. \qquad (2)$$

Vậy $K$ chính là điểm Lemoine. Nếu ta gọi các đường $AM_1, BN_1, CP_1$ là các *đường đối trung* của tam giác $ABC$ thì điểm Lemoine chính là giao các đường đối trung.

Sau đây là một sự mở rộng của hệ thức $(2)$ đối với trường hợp điểm $K$ nằm ngoài tam giác $ABC$. Trên Hình 3, xét miền mặt phẳng $(xBCy)$ gồm các điểm nằm bên trong góc $xAy$ mà không nằm trong tam giác $ABC$ $(*)$. Ta thử đặt câu hỏi: Trong miền $(*)$ có những điểm nào tương tự như điểm $G$ và điểm $K$ không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/figures/10-hinh-3.svg' | relative_url }}" alt="Hình 3 — Mở rộng điểm G và điểm Lemoine K trong miền ngoài (xBCy)">
  <figcaption>Hình 3</figcaption>
</figure>

Xét tương tự như trên có: *Tập hợp những điểm $X$ thuộc miền $(*)$ sao cho hai tam giác $XAB$ và $XBC$ có diện tích bằng nhau là tia $Bz$ song song với tia $Ay$, nghĩa là tia $Bz$ là tập hợp những điểm $X$ thuộc miền $(*)$ mà các khoảng cách từ $X$ đến hai cạnh $AB$ và $BC$ tỉ lệ nghịch với độ dài của các cạnh đó.* Tương tự, tia $Cw$ song song với tia $Ax$ là tập hợp những điểm $X$ thuộc miền $(*)$ mà các khoảng cách từ $X$ đến hai cạnh $AC$ và $BC$ tỉ lệ nghịch với độ dài của các cạnh đó. Giao điểm $A_1$ của $Bz$ và $Cw$ là điểm có vai trò như trọng tâm $G$ của tam giác (tức là điểm có các khoảng cách tới ba cạnh tam giác $ABC$ tương ứng tỉ lệ nghịch với độ dài ba cạnh đó).

Ta lại có tia $Bt$ đối xứng với tia $Bz$ qua đường phân giác của góc $xBC$ là tập hợp những điểm $X$ thuộc miền $(*)$ mà các khoảng cách từ $X$ đến hai cạnh $AB$ và $BC$ tỉ lệ thuận với độ dài của các cạnh đó. Gọi $K_1$ là giao điểm của $Bt$ với tia $AK$ ($K$ là điểm Lemoine). Ta cũng chứng minh được điểm $K_1$ có tính chất

$$\overrightarrow{K_1H_1} - \overrightarrow{K_1E_1} - \overrightarrow{K_1F_1} = \vec{0}$$

(trong đó $H_1, E_1, F_1$ lần lượt là chân của các đường vuông góc hạ từ $K_1$ xuống các đường thẳng $BC, AB, AC$).

Tương tự, ta sẽ tìm thêm được các điểm $B_1, C_1$ thuộc miền ngoài tam giác $ABC$ mà khoảng cách từ mỗi điểm đó tới các cạnh tam giác tương ứng tỉ lệ nghịch với độ dài các cạnh đó. Còn các điểm $K_2, K_3$ thuộc miền ngoài tam giác $ABC$ ứng với các điểm $B_1, C_1$ có vai trò tương tự $K_1$.

Bài viết trên đây là những tìm tòi về tương quan vị trí hình học của trọng tâm tam giác và điểm Lemoine. Giá như có được một hệ thức định lượng hoặc một bất đẳng thức nào đó giữa chúng thì tuyệt biết bao! Tác giả mong muốn như thế nhưng "lực bất tòng tâm", rất mong bạn đọc hưởng ứng về vấn đề này.
