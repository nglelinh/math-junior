---
layout: thtt_article
title: "Giải đáp «Con kiến bò trên khối lập phương» & «Dòng chữ trên bưu thiếp»"
slug: "10-giai-tri-toan-hoc-con-kien-bo-tren-khoi-lap-phuong-va-dong-chu-tren-buu-thiep"
section: "Giải trí toán học"
author: "Đan Quỳnh, An Minh"
issue: 401
month: "11"
year: 2010
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/401/10-giai-tri-toan-hoc-con-kien-bo-tren-khoi-lap-phuong-va-dong-chu-tren-buu-thiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/photos/header-giai-tri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

### Giải đáp: Con kiến bò trên khối lập phương
*(Đề đăng trên THTT số 394, tháng 4 năm 2010)*

Xét hành trình của con kiến theo đường gấp khúc $EFGHIKLMNPQRSTUVWXYZE'$ với điểm kết thúc $E'$ nằm trên cạnh $BB_1$, trong đó $a$ là độ dài cạnh hình lập phương.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/figures/10-khoi-lap-phuong.svg' | relative_url }}" alt="Đường đi của con kiến trên khối lập phương">
  <figcaption>Đường gấp khúc $EFGHIKLMNPQRSTUVWXYZE'$ trên khối lập phương</figcaption>
</figure>

Vì $\widehat{CFG} = \widehat{BFE}$, hai tam giác vuông $FCG$ và $FBE$ đồng dạng nên $\dfrac{CG}{CF} = \dfrac{BE}{BF}$, suy ra $CG = BE = \dfrac{3}{4}a$ và $GD = EB_1 = \dfrac{1}{4}a$. Từ $\triangle GCF \backsim \triangle GDH$, ta thu được $DH = \dfrac{1}{6}a$. Tiếp tục sử dụng các cặp tam giác đồng dạng liên tiếp, ta tính được $IA_1 = \dfrac{1}{6}a$ và $KA_1 = \dfrac{1}{4}a$ với $K \in A_1B_1$ (tức là $KB_1 = 3KA_1$).

Lặp lại quá trình tương tự: từ $K$ đi qua năm mặt tiếp theo con kiến đến $Q \in AA_1$ thỏa mãn $QA_1 = 3QA$; đi qua năm mặt kế tiếp đến $V \in AB$ với $VA = 3VB$; rồi đi qua năm mặt nữa thì đến $E' \in BB_1$ với $E'B = 3E'B_1$. Điều đó chứng tỏ $E' \equiv E$.

*ĐAN QUỲNH*

---

### Dòng chữ trên bưu thiếp

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/401/photos/10-dong-chu-buu-thiep.webp' | relative_url }}" alt="Dòng chữ trên bưu thiếp">
</figure>

Nhân dịp Ngày Nhà giáo Việt Nam 20/11, một thầy giáo Tin học tặng cô giáo Toán bó hoa kèm tấm bưu thiếp có ghi dòng chữ đã được mã hóa thành các dãy chữ số như sau:

```
13900160230050400530435010
11180110972890729310119490

896308710030053073901
937709994012931011181
```

Quy ước mã hóa: mỗi chữ cái tiếng Việt, mỗi dấu thanh đi kèm nguyên âm và khoảng trắng giữa hai từ đều ứng với một mã gồm hai chữ số xếp theo cột dọc (từ $\begin{smallmatrix}0\\0\end{smallmatrix}$ đến $\begin{smallmatrix}9\\9\end{smallmatrix}$).

Khi quan sát, cô giáo nhận ra hầu hết các số hai chữ số đọc theo hàng dọc đều là số nguyên tố, ngoại trừ một số mã có chữ số hàng chục (ở trên) bằng $0$ hoặc $9$. Vì có $25$ số nguyên tố nhỏ hơn $100$ (với các số nguyên tố một chữ số thì viết thêm $0$ ở phía trên để đủ hai chữ số), trong khi bảng mã cần tới $35$ kí tự gồm $29$ chữ cái tiếng Việt (trừ F, J, W, Z), khoảng trắng và $5$ dấu thanh, nên thầy giáo đã bổ sung thêm các mã hai chữ số bắt đầu bằng $0$ hoặc $9$. Hãy giải mã để đọc dòng chữ trên bưu thiếp!

*AN MINH*
