---
layout: thtt_article
title: "Bài toán Josephus"
slug: "06-bai-toan-josephus"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Đặng Hùng Thắng (Trường ĐHKHTN – ĐHQG Hà Nội)"
issue: 306
month: "12"
year: 2002
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/306/06-bai-toan-josephus/
---

## I. Câu chuyện truyền thuyết

Vespasien là hoàng đế La Mã thế kỉ thứ nhất (năm 69–79). Thời ấy, nhà viết sử Josephus cùng 99 người đồng hành bị vây trong hang; đa số muốn tự sát thay vì đầu hàng, chỉ có một người tâm sự với Josephus rằng muốn sống. Josephus đặt ra quy tắc: 100 người đứng thành vòng tròn đánh số từ $1$ đến $100$ theo chiều kim đồng hồ. Người thứ nhất đếm $1$ rồi trao dao cho người thứ hai; người thứ hai đếm $2$ rồi tự sát; người thứ ba đếm $1$, người thứ tư đếm $2$ tự sát... cứ thế xoay vòng cho đến khi còn lại một người duy nhất. Hỏi Josephus cần xếp người muốn sống ở vị trí nào?

Xét lần lượt từng vòng:
- Sau vòng 1 còn: $1, 3, 5, \dots, 97, 99$.
- Sau vòng 2 còn: $1, 5, 9, \dots, 93, 97$.
- Sau vòng 3 còn: $1, 9, 17, \dots, 89, 97$.
- Sau vòng 4 còn: $9, 25, 41, 57, 73, 89$.
- Sau vòng 5 còn: $9, 41, 73$.
- Sau vòng 6 còn: $9, 73$. Cuối cùng còn lại số **$73$**.

## II. Bài toán Josephus

*Giả sử $n$ người đứng thành vòng tròn đánh số từ $1$ tới $n$ theo quy tắc loại bỏ như trên. Gọi $f(n)$ là vị trí người sống sót duy nhất. Tìm công thức của $f(n)$.*

**Lời giải.**
- Nếu $n = 2k$: sau vòng 1 còn $k$ số lẻ $1, 3, 5, \dots, 2k - 1$, đánh số mới thành $1, 2, \dots, k$ (số cũ $2i - 1 \mapsto i$). Do đó:
  $$f(2k) = 2f(k) - 1 \qquad (1).$$
- Nếu $n = 2k + 1$: sau vòng 1 (kể cả số $1$ bị loại ngay sau $2k + 1$) còn $k$ số $3, 5, \dots, 2k + 1$, đánh số mới $2i + 1 \mapsto i$. Do đó:
  $$f(2k + 1) = 2f(k) + 1 \qquad (2).$$

Quy ước $f(1) = 1$, đặt $g(n) = f(n) - 2n - 1$. Từ $(1)$ và $(2)$ ta kiểm tra được:
$$g(2k) = g(2k + 1) = 2g(k) \qquad (3).$$

Vì $g(1) = -2$, nên $g(2^t) = g(2^t + 1) = -2^{t+1}$. Bằng quy nạp theo $k$, nếu $n = 2^{i_1} + 2^{i_2} + \dots + 2^{i_k}$ với $0 \le i_1 < i_2 < \dots < i_k$ thì:
$$g(n) = 2^{i_1} g\left(2^{i_k - i_1} + \dots + 2^{i_2 - i_1} + 1\right) = 2^{i_1} g\left(2^{i_k - i_1} + \dots + 2^{i_2 - i_1}\right) = -2^{i_1} \cdot 2^{i_k - i_1 + 1} = -2^{i_k + 1}.$$

Viết $n$ trong hệ nhị phân: $n = \overline{(1 x_{k-1} \dots x_0)}_2 = \sum_{i=0}^k x_i 2^i$ ($x_k = 1$). Khi đó:
$$f(n) = g(n) + 2n + 1 = -2^{k+1} + \sum_{i=0}^k x_i 2^{i+1} + 1 = \sum_{i=0}^{k-1} x_i 2^{i+1} + 1 = \overline{(x_{k-1} \dots x_0 1)}_2.$$

Nghĩa là $f(n)$ nhận được từ biểu diễn nhị phân của $n$ bằng cách **chuyển chữ số $1$ đầu bên trái sang cuối bên phải**. Chẳng hạn $100 = (1100100)_2 \implies f(100) = (1001001)_2 = 73$.

## III. Bài toán Josephus tổng quát

Giả sử có $n$ người đứng thành vòng tròn và có $k$ người muốn sống sót. Mỗi lần chuyển dao qua $k$ người đến người thứ $k + 1$ thì người đó bị loại, lặp lại cho tới khi còn đúng $k$ người. Gọi $f_k(n)$ là tập vị trí $k$ người sống sót.

Chẳng hạn với $n = 41, k = 2$: sau 7 vòng loại dần còn lại hai số $16$ và $31$, tức $f_2(41) = \{16, 31\}$.

Dưới đây là chương trình Pascal tính $f_k(n)$ *(do Đặng Thế Anh, 12D2, THPT Chu Văn An, Hà Nội lập trình)*:

```pascal
Uses Crt;
const maxN = 10000;
type mangB = array[1..maxN] of Boolean;
var
  n, step : LongInt;
  dx : mangB;

Function next(x : LongInt) : LongInt;
begin
  if (x < n) then next := x + 1 else next := 1;
end;

Function tien(x : LongInt) : LongInt;
var t : LongInt;
begin
  t := x;
  repeat
    t := next(t);
  until (not dx[t]);
  tien := t;
end;

Procedure Main;
var i, j, x : LongInt;
begin
  x := 1;
  FillChar(dx, SizeOf(dx), False);
  for i := 1 to n - step do
  begin
    for j := 1 to step do x := tien(x);
    dx[x] := True;
    x := tien(x);
  end;
  for i := 1 to n do
    if (not dx[i]) then writeln(i);
end;

BEGIN
  Clrscr;
  step := 4;
  n := 200;
  Main;
  readln;
END.
```

Chạy chương trình cho kết quả: $f_2(100) = \{58, 91\}$, $f_2(200) = \{53, 128\}$, $f_3(100) = \{34, 45, 97\}$, $f_4(200) = \{72, 113, 121, 176\}$. Tòa soạn hoan nghênh các lời giải toán học tổng quát từ bạn đọc *(tham khảo thêm THTT số 193 tháng 7/1993 và số 203 tháng 5/1994)*.
